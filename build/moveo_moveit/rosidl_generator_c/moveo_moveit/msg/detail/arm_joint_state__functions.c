// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from moveo_moveit:msg/ArmJointState.idl
// generated code does not contain a copyright notice
#include "moveo_moveit/msg/detail/arm_joint_state__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


bool
moveo_moveit__msg__ArmJointState__init(moveo_moveit__msg__ArmJointState * msg)
{
  if (!msg) {
    return false;
  }
  // position1
  // position2
  // position3
  // position4
  // position5
  // position6
  return true;
}

void
moveo_moveit__msg__ArmJointState__fini(moveo_moveit__msg__ArmJointState * msg)
{
  if (!msg) {
    return;
  }
  // position1
  // position2
  // position3
  // position4
  // position5
  // position6
}

bool
moveo_moveit__msg__ArmJointState__are_equal(const moveo_moveit__msg__ArmJointState * lhs, const moveo_moveit__msg__ArmJointState * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // position1
  if (lhs->position1 != rhs->position1) {
    return false;
  }
  // position2
  if (lhs->position2 != rhs->position2) {
    return false;
  }
  // position3
  if (lhs->position3 != rhs->position3) {
    return false;
  }
  // position4
  if (lhs->position4 != rhs->position4) {
    return false;
  }
  // position5
  if (lhs->position5 != rhs->position5) {
    return false;
  }
  // position6
  if (lhs->position6 != rhs->position6) {
    return false;
  }
  return true;
}

bool
moveo_moveit__msg__ArmJointState__copy(
  const moveo_moveit__msg__ArmJointState * input,
  moveo_moveit__msg__ArmJointState * output)
{
  if (!input || !output) {
    return false;
  }
  // position1
  output->position1 = input->position1;
  // position2
  output->position2 = input->position2;
  // position3
  output->position3 = input->position3;
  // position4
  output->position4 = input->position4;
  // position5
  output->position5 = input->position5;
  // position6
  output->position6 = input->position6;
  return true;
}

moveo_moveit__msg__ArmJointState *
moveo_moveit__msg__ArmJointState__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  moveo_moveit__msg__ArmJointState * msg = (moveo_moveit__msg__ArmJointState *)allocator.allocate(sizeof(moveo_moveit__msg__ArmJointState), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(moveo_moveit__msg__ArmJointState));
  bool success = moveo_moveit__msg__ArmJointState__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
moveo_moveit__msg__ArmJointState__destroy(moveo_moveit__msg__ArmJointState * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    moveo_moveit__msg__ArmJointState__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
moveo_moveit__msg__ArmJointState__Sequence__init(moveo_moveit__msg__ArmJointState__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  moveo_moveit__msg__ArmJointState * data = NULL;

  if (size) {
    data = (moveo_moveit__msg__ArmJointState *)allocator.zero_allocate(size, sizeof(moveo_moveit__msg__ArmJointState), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = moveo_moveit__msg__ArmJointState__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        moveo_moveit__msg__ArmJointState__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
moveo_moveit__msg__ArmJointState__Sequence__fini(moveo_moveit__msg__ArmJointState__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      moveo_moveit__msg__ArmJointState__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

moveo_moveit__msg__ArmJointState__Sequence *
moveo_moveit__msg__ArmJointState__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  moveo_moveit__msg__ArmJointState__Sequence * array = (moveo_moveit__msg__ArmJointState__Sequence *)allocator.allocate(sizeof(moveo_moveit__msg__ArmJointState__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = moveo_moveit__msg__ArmJointState__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
moveo_moveit__msg__ArmJointState__Sequence__destroy(moveo_moveit__msg__ArmJointState__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    moveo_moveit__msg__ArmJointState__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
moveo_moveit__msg__ArmJointState__Sequence__are_equal(const moveo_moveit__msg__ArmJointState__Sequence * lhs, const moveo_moveit__msg__ArmJointState__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!moveo_moveit__msg__ArmJointState__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
moveo_moveit__msg__ArmJointState__Sequence__copy(
  const moveo_moveit__msg__ArmJointState__Sequence * input,
  moveo_moveit__msg__ArmJointState__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(moveo_moveit__msg__ArmJointState);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    moveo_moveit__msg__ArmJointState * data =
      (moveo_moveit__msg__ArmJointState *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!moveo_moveit__msg__ArmJointState__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          moveo_moveit__msg__ArmJointState__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!moveo_moveit__msg__ArmJointState__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
