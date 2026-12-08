// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from robot_interfaces:srv/AddTwoIntegers.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "robot_interfaces/srv/add_two_integers.h"


#ifndef ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__STRUCT_H_
#define ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in srv/AddTwoIntegers in the package robot_interfaces.
typedef struct robot_interfaces__srv__AddTwoIntegers_Request
{
  int64_t operand_one;
  int64_t operand_two;
} robot_interfaces__srv__AddTwoIntegers_Request;

// Struct for a sequence of robot_interfaces__srv__AddTwoIntegers_Request.
typedef struct robot_interfaces__srv__AddTwoIntegers_Request__Sequence
{
  robot_interfaces__srv__AddTwoIntegers_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__srv__AddTwoIntegers_Request__Sequence;

// Constants defined in the message

/// Struct defined in srv/AddTwoIntegers in the package robot_interfaces.
typedef struct robot_interfaces__srv__AddTwoIntegers_Response
{
  int64_t total;
} robot_interfaces__srv__AddTwoIntegers_Response;

// Struct for a sequence of robot_interfaces__srv__AddTwoIntegers_Response.
typedef struct robot_interfaces__srv__AddTwoIntegers_Response__Sequence
{
  robot_interfaces__srv__AddTwoIntegers_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__srv__AddTwoIntegers_Response__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'info'
#include "service_msgs/msg/detail/service_event_info__struct.h"

// constants for array fields with an upper bound
// request
enum
{
  robot_interfaces__srv__AddTwoIntegers_Event__request__MAX_SIZE = 1
};
// response
enum
{
  robot_interfaces__srv__AddTwoIntegers_Event__response__MAX_SIZE = 1
};

/// Struct defined in srv/AddTwoIntegers in the package robot_interfaces.
typedef struct robot_interfaces__srv__AddTwoIntegers_Event
{
  service_msgs__msg__ServiceEventInfo info;
  robot_interfaces__srv__AddTwoIntegers_Request__Sequence request;
  robot_interfaces__srv__AddTwoIntegers_Response__Sequence response;
} robot_interfaces__srv__AddTwoIntegers_Event;

// Struct for a sequence of robot_interfaces__srv__AddTwoIntegers_Event.
typedef struct robot_interfaces__srv__AddTwoIntegers_Event__Sequence
{
  robot_interfaces__srv__AddTwoIntegers_Event * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__srv__AddTwoIntegers_Event__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__STRUCT_H_
