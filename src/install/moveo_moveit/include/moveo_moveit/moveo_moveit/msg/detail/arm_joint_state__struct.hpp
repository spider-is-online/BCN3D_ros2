// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from moveo_moveit:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_HPP_
#define MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__moveo_moveit__msg__ArmJointState __attribute__((deprecated))
#else
# define DEPRECATED__moveo_moveit__msg__ArmJointState __declspec(deprecated)
#endif

namespace moveo_moveit
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct ArmJointState_
{
  using Type = ArmJointState_<ContainerAllocator>;

  explicit ArmJointState_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->position1 = 0;
      this->position2 = 0;
      this->position3 = 0;
      this->position4 = 0;
      this->position5 = 0;
      this->position6 = 0;
    }
  }

  explicit ArmJointState_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->position1 = 0;
      this->position2 = 0;
      this->position3 = 0;
      this->position4 = 0;
      this->position5 = 0;
      this->position6 = 0;
    }
  }

  // field types and members
  using _position1_type =
    int16_t;
  _position1_type position1;
  using _position2_type =
    int16_t;
  _position2_type position2;
  using _position3_type =
    int16_t;
  _position3_type position3;
  using _position4_type =
    int16_t;
  _position4_type position4;
  using _position5_type =
    int16_t;
  _position5_type position5;
  using _position6_type =
    int16_t;
  _position6_type position6;

  // setters for named parameter idiom
  Type & set__position1(
    const int16_t & _arg)
  {
    this->position1 = _arg;
    return *this;
  }
  Type & set__position2(
    const int16_t & _arg)
  {
    this->position2 = _arg;
    return *this;
  }
  Type & set__position3(
    const int16_t & _arg)
  {
    this->position3 = _arg;
    return *this;
  }
  Type & set__position4(
    const int16_t & _arg)
  {
    this->position4 = _arg;
    return *this;
  }
  Type & set__position5(
    const int16_t & _arg)
  {
    this->position5 = _arg;
    return *this;
  }
  Type & set__position6(
    const int16_t & _arg)
  {
    this->position6 = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    moveo_moveit::msg::ArmJointState_<ContainerAllocator> *;
  using ConstRawPtr =
    const moveo_moveit::msg::ArmJointState_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<moveo_moveit::msg::ArmJointState_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<moveo_moveit::msg::ArmJointState_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      moveo_moveit::msg::ArmJointState_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<moveo_moveit::msg::ArmJointState_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      moveo_moveit::msg::ArmJointState_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<moveo_moveit::msg::ArmJointState_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<moveo_moveit::msg::ArmJointState_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<moveo_moveit::msg::ArmJointState_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__moveo_moveit__msg__ArmJointState
    std::shared_ptr<moveo_moveit::msg::ArmJointState_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__moveo_moveit__msg__ArmJointState
    std::shared_ptr<moveo_moveit::msg::ArmJointState_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ArmJointState_ & other) const
  {
    if (this->position1 != other.position1) {
      return false;
    }
    if (this->position2 != other.position2) {
      return false;
    }
    if (this->position3 != other.position3) {
      return false;
    }
    if (this->position4 != other.position4) {
      return false;
    }
    if (this->position5 != other.position5) {
      return false;
    }
    if (this->position6 != other.position6) {
      return false;
    }
    return true;
  }
  bool operator!=(const ArmJointState_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ArmJointState_

// alias to use template instance with default allocator
using ArmJointState =
  moveo_moveit::msg::ArmJointState_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace moveo_moveit

#endif  // MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_HPP_
