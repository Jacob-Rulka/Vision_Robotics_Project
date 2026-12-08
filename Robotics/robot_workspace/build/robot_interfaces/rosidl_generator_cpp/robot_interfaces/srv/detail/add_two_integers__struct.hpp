// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from robot_interfaces:srv/AddTwoIntegers.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "robot_interfaces/srv/add_two_integers.hpp"


#ifndef ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__STRUCT_HPP_
#define ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Request __attribute__((deprecated))
#else
# define DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Request __declspec(deprecated)
#endif

namespace robot_interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct AddTwoIntegers_Request_
{
  using Type = AddTwoIntegers_Request_<ContainerAllocator>;

  explicit AddTwoIntegers_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->operand_one = 0ll;
      this->operand_two = 0ll;
    }
  }

  explicit AddTwoIntegers_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->operand_one = 0ll;
      this->operand_two = 0ll;
    }
  }

  // field types and members
  using _operand_one_type =
    int64_t;
  _operand_one_type operand_one;
  using _operand_two_type =
    int64_t;
  _operand_two_type operand_two;

  // setters for named parameter idiom
  Type & set__operand_one(
    const int64_t & _arg)
  {
    this->operand_one = _arg;
    return *this;
  }
  Type & set__operand_two(
    const int64_t & _arg)
  {
    this->operand_two = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Request
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Request
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const AddTwoIntegers_Request_ & other) const
  {
    if (this->operand_one != other.operand_one) {
      return false;
    }
    if (this->operand_two != other.operand_two) {
      return false;
    }
    return true;
  }
  bool operator!=(const AddTwoIntegers_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct AddTwoIntegers_Request_

// alias to use template instance with default allocator
using AddTwoIntegers_Request =
  robot_interfaces::srv::AddTwoIntegers_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace robot_interfaces


#ifndef _WIN32
# define DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Response __attribute__((deprecated))
#else
# define DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Response __declspec(deprecated)
#endif

namespace robot_interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct AddTwoIntegers_Response_
{
  using Type = AddTwoIntegers_Response_<ContainerAllocator>;

  explicit AddTwoIntegers_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->total = 0ll;
    }
  }

  explicit AddTwoIntegers_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->total = 0ll;
    }
  }

  // field types and members
  using _total_type =
    int64_t;
  _total_type total;

  // setters for named parameter idiom
  Type & set__total(
    const int64_t & _arg)
  {
    this->total = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Response
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Response
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const AddTwoIntegers_Response_ & other) const
  {
    if (this->total != other.total) {
      return false;
    }
    return true;
  }
  bool operator!=(const AddTwoIntegers_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct AddTwoIntegers_Response_

// alias to use template instance with default allocator
using AddTwoIntegers_Response =
  robot_interfaces::srv::AddTwoIntegers_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace robot_interfaces


// Include directives for member types
// Member 'info'
#include "service_msgs/msg/detail/service_event_info__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Event __attribute__((deprecated))
#else
# define DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Event __declspec(deprecated)
#endif

namespace robot_interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct AddTwoIntegers_Event_
{
  using Type = AddTwoIntegers_Event_<ContainerAllocator>;

  explicit AddTwoIntegers_Event_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : info(_init)
  {
    (void)_init;
  }

  explicit AddTwoIntegers_Event_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : info(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _info_type =
    service_msgs::msg::ServiceEventInfo_<ContainerAllocator>;
  _info_type info;
  using _request_type =
    rosidl_runtime_cpp::BoundedVector<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>>>;
  _request_type request;
  using _response_type =
    rosidl_runtime_cpp::BoundedVector<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>>>;
  _response_type response;

  // setters for named parameter idiom
  Type & set__info(
    const service_msgs::msg::ServiceEventInfo_<ContainerAllocator> & _arg)
  {
    this->info = _arg;
    return *this;
  }
  Type & set__request(
    const rosidl_runtime_cpp::BoundedVector<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<robot_interfaces::srv::AddTwoIntegers_Request_<ContainerAllocator>>> & _arg)
  {
    this->request = _arg;
    return *this;
  }
  Type & set__response(
    const rosidl_runtime_cpp::BoundedVector<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>, 1, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<robot_interfaces::srv::AddTwoIntegers_Response_<ContainerAllocator>>> & _arg)
  {
    this->response = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator> *;
  using ConstRawPtr =
    const robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Event
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__robot_interfaces__srv__AddTwoIntegers_Event
    std::shared_ptr<robot_interfaces::srv::AddTwoIntegers_Event_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const AddTwoIntegers_Event_ & other) const
  {
    if (this->info != other.info) {
      return false;
    }
    if (this->request != other.request) {
      return false;
    }
    if (this->response != other.response) {
      return false;
    }
    return true;
  }
  bool operator!=(const AddTwoIntegers_Event_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct AddTwoIntegers_Event_

// alias to use template instance with default allocator
using AddTwoIntegers_Event =
  robot_interfaces::srv::AddTwoIntegers_Event_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace robot_interfaces

namespace robot_interfaces
{

namespace srv
{

struct AddTwoIntegers
{
  using Request = robot_interfaces::srv::AddTwoIntegers_Request;
  using Response = robot_interfaces::srv::AddTwoIntegers_Response;
  using Event = robot_interfaces::srv::AddTwoIntegers_Event;
};

}  // namespace srv

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__SRV__DETAIL__ADD_TWO_INTEGERS__STRUCT_HPP_
