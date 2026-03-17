const state = {
  latest: null,
  dirtyJoints: false,
  dirtyPose: false,
  history: [],
  busy: false,
};

const JOINT_LABELS = {
  Joint_1: "Base",
  Joint_2: "Shoulder",
  Joint_3: "Elbow",
  Joint_4: "Wrist Pitch",
  Joint_5: "Wrist Roll",
};

const jointControls = document.getElementById("jointControls");
const jointReadback = document.getElementById("jointReadback");
const poseReadback = document.getElementById("poseReadback");
const activityFeed = document.getElementById("activityFeed");
const statusText = document.getElementById("statusText");
const ikBadge = document.getElementById("ikBadge");
const trajBadge = document.getElementById("trajBadge");

const poseFields = {
  x: document.getElementById("poseX"),
  y: document.getElementById("poseY"),
  z: document.getElementById("poseZ"),
  roll: document.getElementById("poseRoll"),
  pitch: document.getElementById("posePitch"),
  yaw: document.getElementById("poseYaw"),
};

function formatNumber(value, digits = 3) {
  return Number(value).toFixed(digits);
}

function formatDegrees(value) {
  return `${formatNumber((Number(value) * 180) / Math.PI, 1)} deg`;
}

function friendlyJointLabel(jointName) {
  return JOINT_LABELS[jointName] || jointName;
}

function clamp(value, lower, upper) {
  return Math.min(Math.max(Number(value), lower), upper);
}

function setBusy(button, busy) {
  button.disabled = busy;
  button.dataset.busy = busy ? "true" : "false";
}

function setGlobalBusy(busy) {
  state.busy = busy;
  document.querySelectorAll(".accent-button").forEach((button) => {
    button.disabled = busy;
  });
}

function setStatus(message, level = "info") {
  statusText.textContent = message;
  statusText.style.color =
    level === "error" ? "var(--bad)" : level === "success" ? "var(--good)" : "var(--text)";
}

function addActivity(message, level = "info") {
  const timestamp = new Date().toLocaleTimeString();
  state.history.unshift({ message, level, timestamp });
  state.history = state.history.slice(0, 6);
  activityFeed.innerHTML = "";
  state.history.forEach((entry) => {
    const item = document.createElement("div");
    item.className = `activity-item ${entry.level}`;
    item.innerHTML = `
      <div>${entry.message}</div>
      <div class="activity-time">${entry.timestamp}</div>
    `;
    activityFeed.appendChild(item);
  });
}

function updateBadge(element, ready) {
  element.classList.toggle("ready", Boolean(ready));
  element.classList.toggle("bad", !ready);
}

function getJointRow(jointName) {
  return jointControls.querySelector(`[data-row="${jointName}"]`);
}

function updateJointDraftLabel(jointName, value) {
  const row = getJointRow(jointName);
  if (!row) {
    return;
  }
  row.querySelector(`[data-target="${jointName}"]`).textContent =
    `${formatNumber(value)} rad • ${formatDegrees(value)}`;
}

function applyJointValue(jointName, value, markDirty = true) {
  const row = getJointRow(jointName);
  const limits = state.latest.joint_limits[jointName];
  const clampedValue = clamp(value, limits.lower, limits.upper);
  row.querySelector(".joint-slider").value = clampedValue;
  row.querySelector(".joint-input").value = formatNumber(clampedValue);
  updateJointDraftLabel(jointName, clampedValue);
  state.dirtyJoints = markDirty;
}

function getDraftJointValues() {
  return state.latest.arm_joints.map((jointName) =>
    Number(getJointRow(jointName).querySelector(".joint-input").value)
  );
}

function getPoseDraft() {
  return {
    x: Number(poseFields.x.value),
    y: Number(poseFields.y.value),
    z: Number(poseFields.z.value),
    roll: Number(poseFields.roll.value),
    pitch: Number(poseFields.pitch.value),
    yaw: Number(poseFields.yaw.value),
  };
}

function buildJointControls(snapshot) {
  jointControls.innerHTML = "";
  snapshot.arm_joints.forEach((jointName, index) => {
    const limits = snapshot.joint_limits[jointName];
    const current = snapshot.joint_positions_ordered[index];
    const row = document.createElement("div");
    row.className = "joint-card";
    row.dataset.row = jointName;
    row.innerHTML = `
      <div class="joint-topline">
        <div>
          <div class="joint-name">${friendlyJointLabel(jointName)}</div>
          <div class="joint-live" data-current="${jointName}">
            live ${formatNumber(current)} rad • ${formatDegrees(current)}
          </div>
        </div>
        <div class="limit-pill">${formatDegrees(limits.lower)} to ${formatDegrees(limits.upper)}</div>
      </div>
      <div class="joint-rail">
        <button class="micro-button joint-nudge" data-joint="${jointName}" data-direction="-1" type="button">-</button>
        <input
          class="joint-slider"
          type="range"
          min="${limits.lower}"
          max="${limits.upper}"
          step="0.001"
          value="${current}"
        />
        <button class="micro-button joint-nudge" data-joint="${jointName}" data-direction="1" type="button">+</button>
      </div>
      <div class="joint-bottomline">
        <div class="joint-live" data-target="${jointName}">
          ${formatNumber(current)} rad • ${formatDegrees(current)}
        </div>
        <div class="joint-inline">
          <input class="joint-input" type="number" step="0.001" value="${formatNumber(current)}" />
        </div>
      </div>
    `;

    const slider = row.querySelector(".joint-slider");
    const numberInput = row.querySelector(".joint-input");

    slider.addEventListener("input", () => {
      numberInput.value = formatNumber(slider.value);
      updateJointDraftLabel(jointName, slider.value);
      state.dirtyJoints = true;
    });

    numberInput.addEventListener("input", () => {
      slider.value = numberInput.value;
      updateJointDraftLabel(jointName, numberInput.value);
      state.dirtyJoints = true;
    });

    row.querySelectorAll(".joint-nudge").forEach((button) => {
      button.addEventListener("click", () => {
        const nextValue = Number(numberInput.value) + Number(button.dataset.direction) * 0.05;
        applyJointValue(jointName, nextValue);
      });
    });

    jointControls.appendChild(row);
  });
}

function refreshJointReadback(snapshot) {
  jointReadback.innerHTML = "";
  snapshot.arm_joints.forEach((jointName, index) => {
    const item = document.createElement("div");
    item.className = "readback-item";
    item.innerHTML = `
      <span class="key">${friendlyJointLabel(jointName)}</span>
      <span class="value">${formatNumber(snapshot.joint_positions_ordered[index])} rad</span>
    `;
    jointReadback.appendChild(item);
  });
}

function refreshPoseReadback(snapshot) {
  poseReadback.innerHTML = "";
  if (!snapshot.pose) {
    poseReadback.innerHTML =
      `<div class="readback-item"><span class="key">Pose</span><span class="value">TF unavailable</span></div>`;
    return;
  }

  const entries = [
    ["X", `${formatNumber(snapshot.pose.x)} m`],
    ["Y", `${formatNumber(snapshot.pose.y)} m`],
    ["Z", `${formatNumber(snapshot.pose.z)} m`],
    ["Roll", `${formatNumber(snapshot.pose.roll)} rad`],
    ["Pitch", `${formatNumber(snapshot.pose.pitch)} rad`],
    ["Yaw", `${formatNumber(snapshot.pose.yaw)} rad`],
  ];
  entries.forEach(([label, value]) => {
    const item = document.createElement("div");
    item.className = "readback-item";
    item.innerHTML = `<span class="key">${label}</span><span class="value">${value}</span>`;
    poseReadback.appendChild(item);
  });
}

function syncJointTargets(snapshot) {
  snapshot.arm_joints.forEach((jointName, index) => {
    const row = getJointRow(jointName);
    if (!row) {
      return;
    }
    const current = snapshot.joint_positions_ordered[index];
    if (!state.dirtyJoints) {
      row.querySelector(".joint-slider").value = current;
      row.querySelector(".joint-input").value = formatNumber(current);
      updateJointDraftLabel(jointName, current);
    }
    row.querySelector(`[data-current="${jointName}"]`).textContent =
      `live ${formatNumber(current)} rad • ${formatDegrees(current)}`;
  });
}

function syncPoseFields(pose, markDirty = false) {
  if (!pose) {
    return;
  }
  poseFields.x.value = formatNumber(pose.x);
  poseFields.y.value = formatNumber(pose.y);
  poseFields.z.value = formatNumber(pose.z);
  poseFields.roll.value = formatNumber(pose.roll);
  poseFields.pitch.value = formatNumber(pose.pitch);
  poseFields.yaw.value = formatNumber(pose.yaw);
  state.dirtyPose = markDirty;
}

async function fetchState() {
  const response = await fetch("/api/state");
  const snapshot = await response.json();
  state.latest = snapshot;

  if (!jointControls.children.length) {
    buildJointControls(snapshot);
    syncPoseFields(snapshot.pose, false);
  } else {
    syncJointTargets(snapshot);
  }

  if (!state.dirtyPose) {
    syncPoseFields(snapshot.pose, false);
  }

  refreshJointReadback(snapshot);
  refreshPoseReadback(snapshot);
  updateBadge(ikBadge, snapshot.services.ik_ready);
  updateBadge(trajBadge, snapshot.services.trajectory_ready);
  setStatus(snapshot.status.message, snapshot.status.level);
}

async function postJson(url, payload) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload || {}),
  });
  const result = await response.json();
  if (!response.ok || !result.ok) {
    throw new Error(result.message || "Command failed.");
  }
  return result;
}

async function moveJoints() {
  const button = document.getElementById("sendJointButton");
  try {
    setBusy(button, true);
    setGlobalBusy(true);
    const result = await postJson("/api/joints", {
      positions: getDraftJointValues(),
      motion_time: Number(document.getElementById("jointMoveTime").value),
    });
    state.dirtyJoints = false;
    setStatus(result.message, "success");
    addActivity(result.message, "success");
    await fetchState();
  } catch (error) {
    setStatus(error.message, "error");
    addActivity(error.message, "error");
  } finally {
    setBusy(button, false);
    setGlobalBusy(false);
  }
}

async function movePose(overridePose = null) {
  const button = document.getElementById("sendPoseButton");
  const keepOrientation = document.getElementById("keepOrientation").checked;
  const payload = overridePose || {
    ...getPoseDraft(),
    use_current_orientation: keepOrientation,
    avoid_collisions: document.getElementById("avoidCollisions").checked,
    motion_time: Number(document.getElementById("poseMoveTime").value),
  };

  try {
    setBusy(button, true);
    setGlobalBusy(true);
    const result = await postJson("/api/cartesian", payload);
    state.dirtyJoints = false;
    state.dirtyPose = false;
    setStatus(result.message, "success");
    addActivity(result.message, "success");
    await fetchState();
  } catch (error) {
    setStatus(error.message, "error");
    addActivity(error.message, "error");
  } finally {
    setBusy(button, false);
    setGlobalBusy(false);
  }
}

async function moveHome() {
  const button = document.getElementById("homeButton");
  try {
    setBusy(button, true);
    setGlobalBusy(true);
    const result = await postJson("/api/home", {
      motion_time: Number(document.getElementById("jointMoveTime").value),
    });
    state.dirtyJoints = false;
    state.dirtyPose = false;
    setStatus(result.message, "success");
    addActivity(result.message, "success");
    await fetchState();
  } catch (error) {
    setStatus(error.message, "error");
    addActivity(error.message, "error");
  } finally {
    setBusy(button, false);
    setGlobalBusy(false);
  }
}

function loadHomeDraft() {
  if (!state.latest) {
    return;
  }
  state.latest.arm_joints.forEach((jointName, index) => {
    applyJointValue(jointName, state.latest.home_positions_ordered[index], false);
  });
  state.dirtyJoints = true;
  addActivity("Loaded Home into the joint draft.", "info");
}

function syncAllDrafts() {
  if (!state.latest) {
    return;
  }
  state.dirtyJoints = false;
  state.dirtyPose = false;
  syncJointTargets(state.latest);
  syncPoseFields(state.latest.pose, false);
  addActivity("Draft values synced from the live robot state.", "info");
}

async function nudgePose(axis, direction, magnitude, isAngle = false) {
  if (!state.latest?.pose) {
    setStatus("Tool pose is not available yet.", "error");
    addActivity("Tool pose is not available yet.", "error");
    return;
  }

  const pose = getPoseDraft();
  pose[axis] += magnitude * direction;
  syncPoseFields(pose, true);

  await movePose({
    ...pose,
    use_current_orientation: document.getElementById("keepOrientation").checked && !isAngle,
    avoid_collisions: document.getElementById("avoidCollisions").checked,
    motion_time: Number(document.getElementById("poseMoveTime").value),
  });
}

function wireDraftInputs() {
  Object.values(poseFields).forEach((field) => {
    field.addEventListener("input", () => {
      state.dirtyPose = true;
    });
  });
}

function wireKeyboardShortcuts() {
  window.addEventListener("keydown", async (event) => {
    const activeTag = document.activeElement?.tagName || "";
    if (activeTag === "INPUT" || activeTag === "TEXTAREA" || state.busy) {
      return;
    }

    if (event.key === "h" || event.key === "H") {
      event.preventDefault();
      await moveHome();
      return;
    }
    if (event.key === "Enter") {
      event.preventDefault();
      await movePose();
      return;
    }

    const step = Number(document.getElementById("nudgeStep").value);
    if (event.key === "ArrowUp") {
      event.preventDefault();
      await nudgePose("y", 1, step);
    } else if (event.key === "ArrowDown") {
      event.preventDefault();
      await nudgePose("y", -1, step);
    } else if (event.key === "ArrowLeft") {
      event.preventDefault();
      await nudgePose("x", -1, step);
    } else if (event.key === "ArrowRight") {
      event.preventDefault();
      await nudgePose("x", 1, step);
    } else if (event.key === "PageUp") {
      event.preventDefault();
      await nudgePose("z", 1, step);
    } else if (event.key === "PageDown") {
      event.preventDefault();
      await nudgePose("z", -1, step);
    }
  });
}

function wireActions() {
  wireDraftInputs();
  wireKeyboardShortcuts();

  const syncPoseFromCurrent = () => {
    if (state.latest?.pose) {
      syncPoseFields(state.latest.pose, false);
      addActivity("Pose draft copied from the live tool pose.", "info");
    }
  };

  document.getElementById("homeButton").addEventListener("click", moveHome);
  document.getElementById("syncAllButton").addEventListener("click", syncAllDrafts);
  document.getElementById("useCurrentPoseTopButton").addEventListener("click", syncPoseFromCurrent);
  document.getElementById("loadHomeDraftButton").addEventListener("click", loadHomeDraft);

  document.getElementById("syncJointsButton").addEventListener("click", () => {
    if (state.latest) {
      state.dirtyJoints = false;
      syncJointTargets(state.latest);
      addActivity("Joint draft synced to the live robot state.", "info");
    }
  });

  document.getElementById("useCurrentPoseButton").addEventListener("click", syncPoseFromCurrent);

  document.getElementById("resetJointDraftButton").addEventListener("click", () => {
    if (state.latest) {
      state.dirtyJoints = false;
      syncJointTargets(state.latest);
      addActivity("Joint draft reset to live values.", "info");
    }
  });

  document.getElementById("resetPoseDraftButton").addEventListener("click", () => {
    if (state.latest?.pose) {
      state.dirtyPose = false;
      syncPoseFields(state.latest.pose, false);
      addActivity("Pose draft reset to live values.", "info");
    }
  });

  document.getElementById("sendJointButton").addEventListener("click", moveJoints);
  document.getElementById("sendPoseButton").addEventListener("click", () => movePose());

  document.querySelectorAll(".nudge-button").forEach((button) => {
    button.addEventListener("click", async () => {
      const step = Number(document.getElementById("nudgeStep").value);
      await nudgePose(button.dataset.axis, Number(button.dataset.direction), step);
    });
  });

  document.querySelectorAll(".orientation-button").forEach((button) => {
    button.addEventListener("click", async () => {
      const step = Number(document.getElementById("angleStep").value);
      document.getElementById("keepOrientation").checked = false;
      await nudgePose(button.dataset.angle, Number(button.dataset.direction), step, true);
    });
  });
}

async function start() {
  wireActions();
  addActivity("Moveo cockpit is opening.", "info");
  try {
    await fetchState();
  } catch (error) {
    setStatus(error.message, "error");
    addActivity(error.message, "error");
  }
  window.setInterval(async () => {
    try {
      await fetchState();
    } catch (error) {
      setStatus(error.message, "error");
      addActivity(error.message, "error");
    }
  }, 800);
}

start();
