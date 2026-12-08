// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from custom_msgs:srv/MyTime.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "custom_msgs/srv/my_time.h"


#ifndef CUSTOM_MSGS__SRV__DETAIL__MY_TIME__STRUCT_H_
#define CUSTOM_MSGS__SRV__DETAIL__MY_TIME__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'array'
#include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in srv/MyTime in the package custom_msgs.
typedef struct custom_msgs__srv__MyTime_Request
{
  rosidl_runtime_c__int32__Sequence array;
} custom_msgs__srv__MyTime_Request;

// Struct for a sequence of custom_msgs__srv__MyTime_Request.
typedef struct custom_msgs__srv__MyTime_Request__Sequence
{
  custom_msgs__srv__MyTime_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} custom_msgs__srv__MyTime_Request__Sequence;

// Constants defined in the message

/// Struct defined in srv/MyTime in the package custom_msgs.
typedef struct custom_msgs__srv__MyTime_Response
{
  int32_t average;
} custom_msgs__srv__MyTime_Response;

// Struct for a sequence of custom_msgs__srv__MyTime_Response.
typedef struct custom_msgs__srv__MyTime_Response__Sequence
{
  custom_msgs__srv__MyTime_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} custom_msgs__srv__MyTime_Response__Sequence;

// Constants defined in the message

// Include directives for member types
// Member 'info'
#include "service_msgs/msg/detail/service_event_info__struct.h"

// constants for array fields with an upper bound
// request
enum
{
  custom_msgs__srv__MyTime_Event__request__MAX_SIZE = 1
};
// response
enum
{
  custom_msgs__srv__MyTime_Event__response__MAX_SIZE = 1
};

/// Struct defined in srv/MyTime in the package custom_msgs.
typedef struct custom_msgs__srv__MyTime_Event
{
  service_msgs__msg__ServiceEventInfo info;
  custom_msgs__srv__MyTime_Request__Sequence request;
  custom_msgs__srv__MyTime_Response__Sequence response;
} custom_msgs__srv__MyTime_Event;

// Struct for a sequence of custom_msgs__srv__MyTime_Event.
typedef struct custom_msgs__srv__MyTime_Event__Sequence
{
  custom_msgs__srv__MyTime_Event * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} custom_msgs__srv__MyTime_Event__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // CUSTOM_MSGS__SRV__DETAIL__MY_TIME__STRUCT_H_
