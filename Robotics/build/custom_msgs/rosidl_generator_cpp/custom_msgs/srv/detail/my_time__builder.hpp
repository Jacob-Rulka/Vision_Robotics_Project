// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from custom_msgs:srv/MyTime.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "custom_msgs/srv/my_time.hpp"


#ifndef CUSTOM_MSGS__SRV__DETAIL__MY_TIME__BUILDER_HPP_
#define CUSTOM_MSGS__SRV__DETAIL__MY_TIME__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "custom_msgs/srv/detail/my_time__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace custom_msgs
{

namespace srv
{

namespace builder
{

class Init_MyTime_Request_array
{
public:
  Init_MyTime_Request_array()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::custom_msgs::srv::MyTime_Request array(::custom_msgs::srv::MyTime_Request::_array_type arg)
  {
    msg_.array = std::move(arg);
    return std::move(msg_);
  }

private:
  ::custom_msgs::srv::MyTime_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::custom_msgs::srv::MyTime_Request>()
{
  return custom_msgs::srv::builder::Init_MyTime_Request_array();
}

}  // namespace custom_msgs


namespace custom_msgs
{

namespace srv
{

namespace builder
{

class Init_MyTime_Response_average
{
public:
  Init_MyTime_Response_average()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::custom_msgs::srv::MyTime_Response average(::custom_msgs::srv::MyTime_Response::_average_type arg)
  {
    msg_.average = std::move(arg);
    return std::move(msg_);
  }

private:
  ::custom_msgs::srv::MyTime_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::custom_msgs::srv::MyTime_Response>()
{
  return custom_msgs::srv::builder::Init_MyTime_Response_average();
}

}  // namespace custom_msgs


namespace custom_msgs
{

namespace srv
{

namespace builder
{

class Init_MyTime_Event_response
{
public:
  explicit Init_MyTime_Event_response(::custom_msgs::srv::MyTime_Event & msg)
  : msg_(msg)
  {}
  ::custom_msgs::srv::MyTime_Event response(::custom_msgs::srv::MyTime_Event::_response_type arg)
  {
    msg_.response = std::move(arg);
    return std::move(msg_);
  }

private:
  ::custom_msgs::srv::MyTime_Event msg_;
};

class Init_MyTime_Event_request
{
public:
  explicit Init_MyTime_Event_request(::custom_msgs::srv::MyTime_Event & msg)
  : msg_(msg)
  {}
  Init_MyTime_Event_response request(::custom_msgs::srv::MyTime_Event::_request_type arg)
  {
    msg_.request = std::move(arg);
    return Init_MyTime_Event_response(msg_);
  }

private:
  ::custom_msgs::srv::MyTime_Event msg_;
};

class Init_MyTime_Event_info
{
public:
  Init_MyTime_Event_info()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MyTime_Event_request info(::custom_msgs::srv::MyTime_Event::_info_type arg)
  {
    msg_.info = std::move(arg);
    return Init_MyTime_Event_request(msg_);
  }

private:
  ::custom_msgs::srv::MyTime_Event msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::custom_msgs::srv::MyTime_Event>()
{
  return custom_msgs::srv::builder::Init_MyTime_Event_info();
}

}  // namespace custom_msgs

#endif  // CUSTOM_MSGS__SRV__DETAIL__MY_TIME__BUILDER_HPP_
