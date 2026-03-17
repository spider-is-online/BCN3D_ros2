// generated from rosidl_typesupport_fastrtps_cpp/resource/idl__rosidl_typesupport_fastrtps_cpp.hpp.em
// with input from moveo_moveit:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
#define MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_

#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "moveo_moveit/msg/rosidl_typesupport_fastrtps_cpp__visibility_control.h"
#include "moveo_moveit/msg/detail/arm_joint_state__struct.hpp"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

#include "fastcdr/Cdr.h"

namespace moveo_moveit
{

namespace msg
{

namespace typesupport_fastrtps_cpp
{

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_moveo_moveit
cdr_serialize(
  const moveo_moveit::msg::ArmJointState & ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_moveo_moveit
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  moveo_moveit::msg::ArmJointState & ros_message);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_moveo_moveit
get_serialized_size(
  const moveo_moveit::msg::ArmJointState & ros_message,
  size_t current_alignment);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_moveo_moveit
max_serialized_size_ArmJointState(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

}  // namespace typesupport_fastrtps_cpp

}  // namespace msg

}  // namespace moveo_moveit

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_moveo_moveit
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, moveo_moveit, msg, ArmJointState)();

#ifdef __cplusplus
}
#endif

#endif  // MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
