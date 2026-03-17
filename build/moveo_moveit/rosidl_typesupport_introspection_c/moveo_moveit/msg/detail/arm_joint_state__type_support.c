// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from moveo_moveit:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "moveo_moveit/msg/detail/arm_joint_state__rosidl_typesupport_introspection_c.h"
#include "moveo_moveit/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "moveo_moveit/msg/detail/arm_joint_state__functions.h"
#include "moveo_moveit/msg/detail/arm_joint_state__struct.h"


#ifdef __cplusplus
extern "C"
{
#endif

void moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  moveo_moveit__msg__ArmJointState__init(message_memory);
}

void moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_fini_function(void * message_memory)
{
  moveo_moveit__msg__ArmJointState__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_message_member_array[6] = {
  {
    "position1",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT16,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(moveo_moveit__msg__ArmJointState, position1),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "position2",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT16,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(moveo_moveit__msg__ArmJointState, position2),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "position3",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT16,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(moveo_moveit__msg__ArmJointState, position3),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "position4",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT16,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(moveo_moveit__msg__ArmJointState, position4),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "position5",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT16,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(moveo_moveit__msg__ArmJointState, position5),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "position6",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT16,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(moveo_moveit__msg__ArmJointState, position6),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_message_members = {
  "moveo_moveit__msg",  // message namespace
  "ArmJointState",  // message name
  6,  // number of fields
  sizeof(moveo_moveit__msg__ArmJointState),
  moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_message_member_array,  // message members
  moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_init_function,  // function to initialize message memory (memory has to be allocated)
  moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_message_type_support_handle = {
  0,
  &moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_moveo_moveit
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, moveo_moveit, msg, ArmJointState)() {
  if (!moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_message_type_support_handle.typesupport_identifier) {
    moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &moveo_moveit__msg__ArmJointState__rosidl_typesupport_introspection_c__ArmJointState_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
