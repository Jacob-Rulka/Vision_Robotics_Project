// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from robot_interfaces:srv/AddTwoIntegers.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "robot_interfaces/srv/add_two_integers.hpp"


#ifndef ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__TRAITS_HPP_
#define ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "robot_interfaces/srv/detail/add_two_integers__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace robot_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const AddTwoIntegers_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: operand_one
  {
    out << "operand_one: ";
    rosidl_generator_traits::value_to_yaml(msg.operand_one, out);
    out << ", ";
  }

  // member: operand_two
  {
    out << "operand_two: ";
    rosidl_generator_traits::value_to_yaml(msg.operand_two, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const AddTwoIntegers_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: operand_one
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "operand_one: ";
    rosidl_generator_traits::value_to_yaml(msg.operand_one, out);
    out << "\n";
  }

  // member: operand_two
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "operand_two: ";
    rosidl_generator_traits::value_to_yaml(msg.operand_two, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const AddTwoIntegers_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace robot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use robot_interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const robot_interfaces::srv::AddTwoIntegers_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  robot_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use robot_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const robot_interfaces::srv::AddTwoIntegers_Request & msg)
{
  return robot_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<robot_interfaces::srv::AddTwoIntegers_Request>()
{
  return "robot_interfaces::srv::AddTwoIntegers_Request";
}

template<>
inline const char * name<robot_interfaces::srv::AddTwoIntegers_Request>()
{
  return "robot_interfaces/srv/AddTwoIntegers_Request";
}

template<>
struct has_fixed_size<robot_interfaces::srv::AddTwoIntegers_Request>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<robot_interfaces::srv::AddTwoIntegers_Request>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<robot_interfaces::srv::AddTwoIntegers_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace robot_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const AddTwoIntegers_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: total
  {
    out << "total: ";
    rosidl_generator_traits::value_to_yaml(msg.total, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const AddTwoIntegers_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: total
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "total: ";
    rosidl_generator_traits::value_to_yaml(msg.total, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const AddTwoIntegers_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace robot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use robot_interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const robot_interfaces::srv::AddTwoIntegers_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  robot_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use robot_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const robot_interfaces::srv::AddTwoIntegers_Response & msg)
{
  return robot_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<robot_interfaces::srv::AddTwoIntegers_Response>()
{
  return "robot_interfaces::srv::AddTwoIntegers_Response";
}

template<>
inline const char * name<robot_interfaces::srv::AddTwoIntegers_Response>()
{
  return "robot_interfaces/srv/AddTwoIntegers_Response";
}

template<>
struct has_fixed_size<robot_interfaces::srv::AddTwoIntegers_Response>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<robot_interfaces::srv::AddTwoIntegers_Response>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<robot_interfaces::srv::AddTwoIntegers_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'info'
#include "service_msgs/msg/detail/service_event_info__traits.hpp"

namespace robot_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const AddTwoIntegers_Event & msg,
  std::ostream & out)
{
  out << "{";
  // member: info
  {
    out << "info: ";
    to_flow_style_yaml(msg.info, out);
    out << ", ";
  }

  // member: request
  {
    if (msg.request.size() == 0) {
      out << "request: []";
    } else {
      out << "request: [";
      size_t pending_items = msg.request.size();
      for (auto item : msg.request) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: response
  {
    if (msg.response.size() == 0) {
      out << "response: []";
    } else {
      out << "response: [";
      size_t pending_items = msg.response.size();
      for (auto item : msg.response) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const AddTwoIntegers_Event & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: info
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "info:\n";
    to_block_style_yaml(msg.info, out, indentation + 2);
  }

  // member: request
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.request.size() == 0) {
      out << "request: []\n";
    } else {
      out << "request:\n";
      for (auto item : msg.request) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }

  // member: response
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.response.size() == 0) {
      out << "response: []\n";
    } else {
      out << "response:\n";
      for (auto item : msg.response) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const AddTwoIntegers_Event & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace robot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use robot_interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const robot_interfaces::srv::AddTwoIntegers_Event & msg,
  std::ostream & out, size_t indentation = 0)
{
  robot_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use robot_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const robot_interfaces::srv::AddTwoIntegers_Event & msg)
{
  return robot_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<robot_interfaces::srv::AddTwoIntegers_Event>()
{
  return "robot_interfaces::srv::AddTwoIntegers_Event";
}

template<>
inline const char * name<robot_interfaces::srv::AddTwoIntegers_Event>()
{
  return "robot_interfaces/srv/AddTwoIntegers_Event";
}

template<>
struct has_fixed_size<robot_interfaces::srv::AddTwoIntegers_Event>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<robot_interfaces::srv::AddTwoIntegers_Event>
  : std::integral_constant<bool, has_bounded_size<robot_interfaces::srv::AddTwoIntegers_Request>::value && has_bounded_size<robot_interfaces::srv::AddTwoIntegers_Response>::value && has_bounded_size<service_msgs::msg::ServiceEventInfo>::value> {};

template<>
struct is_message<robot_interfaces::srv::AddTwoIntegers_Event>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<robot_interfaces::srv::AddTwoIntegers>()
{
  return "robot_interfaces::srv::AddTwoIntegers";
}

template<>
inline const char * name<robot_interfaces::srv::AddTwoIntegers>()
{
  return "robot_interfaces/srv/AddTwoIntegers";
}

template<>
struct has_fixed_size<robot_interfaces::srv::AddTwoIntegers>
  : std::integral_constant<
    bool,
    has_fixed_size<robot_interfaces::srv::AddTwoIntegers_Request>::value &&
    has_fixed_size<robot_interfaces::srv::AddTwoIntegers_Response>::value
  >
{
};

template<>
struct has_bounded_size<robot_interfaces::srv::AddTwoIntegers>
  : std::integral_constant<
    bool,
    has_bounded_size<robot_interfaces::srv::AddTwoIntegers_Request>::value &&
    has_bounded_size<robot_interfaces::srv::AddTwoIntegers_Response>::value
  >
{
};

template<>
struct is_service<robot_interfaces::srv::AddTwoIntegers>
  : std::true_type
{
};

template<>
struct is_service_request<robot_interfaces::srv::AddTwoIntegers_Request>
  : std::true_type
{
};

template<>
struct is_service_response<robot_interfaces::srv::AddTwoIntegers_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__TRAITS_HPP_
