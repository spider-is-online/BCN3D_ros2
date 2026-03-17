// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from moveo_moveit:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__FUNCTIONS_H_
#define MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "moveo_moveit/msg/rosidl_generator_c__visibility_control.h"

#include "moveo_moveit/msg/detail/arm_joint_state__struct.h"

/// Initialize msg/ArmJointState message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * moveo_moveit__msg__ArmJointState
 * )) before or use
 * moveo_moveit__msg__ArmJointState__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
bool
moveo_moveit__msg__ArmJointState__init(moveo_moveit__msg__ArmJointState * msg);

/// Finalize msg/ArmJointState message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
void
moveo_moveit__msg__ArmJointState__fini(moveo_moveit__msg__ArmJointState * msg);

/// Create msg/ArmJointState message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * moveo_moveit__msg__ArmJointState__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
moveo_moveit__msg__ArmJointState *
moveo_moveit__msg__ArmJointState__create();

/// Destroy msg/ArmJointState message.
/**
 * It calls
 * moveo_moveit__msg__ArmJointState__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
void
moveo_moveit__msg__ArmJointState__destroy(moveo_moveit__msg__ArmJointState * msg);

/// Check for msg/ArmJointState message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
bool
moveo_moveit__msg__ArmJointState__are_equal(const moveo_moveit__msg__ArmJointState * lhs, const moveo_moveit__msg__ArmJointState * rhs);

/// Copy a msg/ArmJointState message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
bool
moveo_moveit__msg__ArmJointState__copy(
  const moveo_moveit__msg__ArmJointState * input,
  moveo_moveit__msg__ArmJointState * output);

/// Initialize array of msg/ArmJointState messages.
/**
 * It allocates the memory for the number of elements and calls
 * moveo_moveit__msg__ArmJointState__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
bool
moveo_moveit__msg__ArmJointState__Sequence__init(moveo_moveit__msg__ArmJointState__Sequence * array, size_t size);

/// Finalize array of msg/ArmJointState messages.
/**
 * It calls
 * moveo_moveit__msg__ArmJointState__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
void
moveo_moveit__msg__ArmJointState__Sequence__fini(moveo_moveit__msg__ArmJointState__Sequence * array);

/// Create array of msg/ArmJointState messages.
/**
 * It allocates the memory for the array and calls
 * moveo_moveit__msg__ArmJointState__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
moveo_moveit__msg__ArmJointState__Sequence *
moveo_moveit__msg__ArmJointState__Sequence__create(size_t size);

/// Destroy array of msg/ArmJointState messages.
/**
 * It calls
 * moveo_moveit__msg__ArmJointState__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
void
moveo_moveit__msg__ArmJointState__Sequence__destroy(moveo_moveit__msg__ArmJointState__Sequence * array);

/// Check for msg/ArmJointState message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
bool
moveo_moveit__msg__ArmJointState__Sequence__are_equal(const moveo_moveit__msg__ArmJointState__Sequence * lhs, const moveo_moveit__msg__ArmJointState__Sequence * rhs);

/// Copy an array of msg/ArmJointState messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_moveo_moveit
bool
moveo_moveit__msg__ArmJointState__Sequence__copy(
  const moveo_moveit__msg__ArmJointState__Sequence * input,
  moveo_moveit__msg__ArmJointState__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // MOVEO_MOVEIT__MSG__DETAIL__ARM_JOINT_STATE__FUNCTIONS_H_
