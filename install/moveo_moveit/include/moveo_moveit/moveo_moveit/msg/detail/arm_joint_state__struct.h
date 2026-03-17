// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from moveo_moveit:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_H_
#define MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/ArmJointState in the package moveo_moveit.
typedef struct moveo_moveit__msg__ArmJointState
{
  int16_t position1;
  int16_t position2;
  int16_t position3;
  int16_t position4;
  int16_t position5;
  int16_t position6;
} moveo_moveit__msg__ArmJointState;

// Struct for a sequence of moveo_moveit__msg__ArmJointState.
typedef struct moveo_moveit__msg__ArmJointState__Sequence
{
  moveo_moveit__msg__ArmJointState * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} moveo_moveit__msg__ArmJointState__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_H_
