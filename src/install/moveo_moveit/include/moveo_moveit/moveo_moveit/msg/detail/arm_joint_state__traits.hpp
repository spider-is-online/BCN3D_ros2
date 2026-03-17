// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from moveo_moveit:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__TRAITS_HPP_
#define MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "moveo_moveit/msg/detail/arm_joint_state__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace moveo_moveit
{

namespace msg
{

inline void to_flow_style_yaml(
  const ArmJointState & msg,
  std::ostream & out)
{
  out << "{";
  // member: position1
  {
    out << "position1: ";
    rosidl_generator_traits::value_to_yaml(msg.position1, out);
    out << ", ";
  }

  // member: position2
  {
    out << "position2: ";
    rosidl_generator_traits::value_to_yaml(msg.position2, out);
    out << ", ";
  }

  // member: position3
  {
    out << "position3: ";
    rosidl_generator_traits::value_to_yaml(msg.position3, out);
    out << ", ";
  }

  // member: position4
  {
    out << "position4: ";
    rosidl_generator_traits::value_to_yaml(msg.position4, out);
    out << ", ";
  }

  // member: position5
  {
    out << "position5: ";
    rosidl_generator_traits::value_to_yaml(msg.position5, out);
    out << ", ";
  }

  // member: position6
  {
    out << "position6: ";
    rosidl_generator_traits::value_to_yaml(msg.position6, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ArmJointState & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: position1
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position1: ";
    rosidl_generator_traits::value_to_yaml(msg.position1, out);
    out << "\n";
  }

  // member: position2
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position2: ";
    rosidl_generator_traits::value_to_yaml(msg.position2, out);
    out << "\n";
  }

  // member: position3
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position3: ";
    rosidl_generator_traits::value_to_yaml(msg.position3, out);
    out << "\n";
  }

  // member: position4
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position4: ";
    rosidl_generator_traits::value_to_yaml(msg.position4, out);
    out << "\n";
  }

  // member: position5
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position5: ";
    rosidl_generator_traits::value_to_yaml(msg.position5, out);
    out << "\n";
  }

  // member: position6
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position6: ";
    rosidl_generator_traits::value_to_yaml(msg.position6, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ArmJointState & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace moveo_moveit

namespace rosidl_generator_traits
{

[[deprecated("use moveo_moveit::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const moveo_moveit::msg::ArmJointState & msg,
  std::ostream & out, size_t indentation = 0)
{
  moveo_moveit::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use moveo_moveit::msg::to_yaml() instead")]]
inline std::string to_yaml(const moveo_moveit::msg::ArmJointState & msg)
{
  return moveo_moveit::msg::to_yaml(msg);
}

template<>
inline const char * data_type<moveo_moveit::msg::ArmJointState>()
{
  return "moveo_moveit::msg::ArmJointState";
}

template<>
inline const char * name<moveo_moveit::msg::ArmJointState>()
{
  return "moveo_moveit/msg/ArmJointState";
}

template<>
struct has_fixed_size<moveo_moveit::msg::ArmJointState>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<moveo_moveit::msg::ArmJointState>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<moveo_moveit::msg::ArmJointState>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__TRAITS_HPP_
