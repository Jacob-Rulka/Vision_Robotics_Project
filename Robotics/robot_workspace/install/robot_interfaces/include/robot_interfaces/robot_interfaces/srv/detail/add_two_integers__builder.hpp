// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from robot_interfaces:srv/AddTwoIntegers.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "robot_interfaces/srv/add_two_integers.hpp"


#ifndef ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__BUILDER_HPP_
#define ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "robot_interfaces/srv/detail/add_two_integers__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace robot_interfaces
{

namespace srv
{

namespace builder
{

class Init_AddTwoIntegers_Request_operand_two
{
public:
  explicit Init_AddTwoIntegers_Request_operand_two(::robot_interfaces::srv::AddTwoIntegers_Request & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::srv::AddTwoIntegers_Request operand_two(::robot_interfaces::srv::AddTwoIntegers_Request::_operand_two_type arg)
  {
    msg_.operand_two = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::srv::AddTwoIntegers_Request msg_;
};

class Init_AddTwoIntegers_Request_operand_one
{
public:
  Init_AddTwoIntegers_Request_operand_one()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_AddTwoIntegers_Request_operand_two operand_one(::robot_interfaces::srv::AddTwoIntegers_Request::_operand_one_type arg)
  {
    msg_.operand_one = std::move(arg);
    return Init_AddTwoIntegers_Request_operand_two(msg_);
  }

private:
  ::robot_interfaces::srv::AddTwoIntegers_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::srv::AddTwoIntegers_Request>()
{
  return robot_interfaces::srv::builder::Init_AddTwoIntegers_Request_operand_one();
}

}  // namespace robot_interfaces


namespace robot_interfaces
{

namespace srv
{

namespace builder
{

class Init_AddTwoIntegers_Response_total
{
public:
  Init_AddTwoIntegers_Response_total()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::robot_interfaces::srv::AddTwoIntegers_Response total(::robot_interfaces::srv::AddTwoIntegers_Response::_total_type arg)
  {
    msg_.total = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::srv::AddTwoIntegers_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::srv::AddTwoIntegers_Response>()
{
  return robot_interfaces::srv::builder::Init_AddTwoIntegers_Response_total();
}

}  // namespace robot_interfaces


namespace robot_interfaces
{

namespace srv
{

namespace builder
{

class Init_AddTwoIntegers_Event_response
{
public:
  explicit Init_AddTwoIntegers_Event_response(::robot_interfaces::srv::AddTwoIntegers_Event & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::srv::AddTwoIntegers_Event response(::robot_interfaces::srv::AddTwoIntegers_Event::_response_type arg)
  {
    msg_.response = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::srv::AddTwoIntegers_Event msg_;
};

class Init_AddTwoIntegers_Event_request
{
public:
  explicit Init_AddTwoIntegers_Event_request(::robot_interfaces::srv::AddTwoIntegers_Event & msg)
  : msg_(msg)
  {}
  Init_AddTwoIntegers_Event_response request(::robot_interfaces::srv::AddTwoIntegers_Event::_request_type arg)
  {
    msg_.request = std::move(arg);
    return Init_AddTwoIntegers_Event_response(msg_);
  }

private:
  ::robot_interfaces::srv::AddTwoIntegers_Event msg_;
};

class Init_AddTwoIntegers_Event_info
{
public:
  Init_AddTwoIntegers_Event_info()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_AddTwoIntegers_Event_request info(::robot_interfaces::srv::AddTwoIntegers_Event::_info_type arg)
  {
    msg_.info = std::move(arg);
    return Init_AddTwoIntegers_Event_request(msg_);
  }

private:
  ::robot_interfaces::srv::AddTwoIntegers_Event msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::srv::AddTwoIntegers_Event>()
{
  return robot_interfaces::srv::builder::Init_AddTwoIntegers_Event_info();
}

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__BUILDER_HPP_
