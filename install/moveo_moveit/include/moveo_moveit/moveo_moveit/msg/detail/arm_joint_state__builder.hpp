// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from moveo_moveit:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__BUILDER_HPP_
#define MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "moveo_moveit/msg/detail/arm_joint_state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace moveo_moveit
{

namespace msg
{

namespace builder
{

class Init_ArmJointState_position6
{
public:
  explicit Init_ArmJointState_position6(::moveo_moveit::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  ::moveo_moveit::msg::ArmJointState position6(::moveo_moveit::msg::ArmJointState::_position6_type arg)
  {
    msg_.position6 = std::move(arg);
    return std::move(msg_);
  }

private:
  ::moveo_moveit::msg::ArmJointState msg_;
};

class Init_ArmJointState_position5
{
public:
  explicit Init_ArmJointState_position5(::moveo_moveit::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_position6 position5(::moveo_moveit::msg::ArmJointState::_position5_type arg)
  {
    msg_.position5 = std::move(arg);
    return Init_ArmJointState_position6(msg_);
  }

private:
  ::moveo_moveit::msg::ArmJointState msg_;
};

class Init_ArmJointState_position4
{
public:
  explicit Init_ArmJointState_position4(::moveo_moveit::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_position5 position4(::moveo_moveit::msg::ArmJointState::_position4_type arg)
  {
    msg_.position4 = std::move(arg);
    return Init_ArmJointState_position5(msg_);
  }

private:
  ::moveo_moveit::msg::ArmJointState msg_;
};

class Init_ArmJointState_position3
{
public:
  explicit Init_ArmJointState_position3(::moveo_moveit::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_position4 position3(::moveo_moveit::msg::ArmJointState::_position3_type arg)
  {
    msg_.position3 = std::move(arg);
    return Init_ArmJointState_position4(msg_);
  }

private:
  ::moveo_moveit::msg::ArmJointState msg_;
};

class Init_ArmJointState_position2
{
public:
  explicit Init_ArmJointState_position2(::moveo_moveit::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_position3 position2(::moveo_moveit::msg::ArmJointState::_position2_type arg)
  {
    msg_.position2 = std::move(arg);
    return Init_ArmJointState_position3(msg_);
  }

private:
  ::moveo_moveit::msg::ArmJointState msg_;
};

class Init_ArmJointState_position1
{
public:
  Init_ArmJointState_position1()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ArmJointState_position2 position1(::moveo_moveit::msg::ArmJointState::_position1_type arg)
  {
    msg_.position1 = std::move(arg);
    return Init_ArmJointState_position2(msg_);
  }

private:
  ::moveo_moveit::msg::ArmJointState msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::moveo_moveit::msg::ArmJointState>()
{
  return moveo_moveit::msg::builder::Init_ArmJointState_position1();
}

}  // namespace moveo_moveit

#endif  // MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__BUILDER_HPP_
