#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};




// Corresponds to robot_interfaces__srv__AddTwoIntegers_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct AddTwoIntegers_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub operand_one: i64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub operand_two: i64,

}



impl Default for AddTwoIntegers_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::AddTwoIntegers_Request::default())
  }
}

impl rosidl_runtime_rs::Message for AddTwoIntegers_Request {
  type RmwMsg = super::srv::rmw::AddTwoIntegers_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        operand_one: msg.operand_one,
        operand_two: msg.operand_two,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      operand_one: msg.operand_one,
      operand_two: msg.operand_two,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      operand_one: msg.operand_one,
      operand_two: msg.operand_two,
    }
  }
}


// Corresponds to robot_interfaces__srv__AddTwoIntegers_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct AddTwoIntegers_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub total: i64,

}



impl Default for AddTwoIntegers_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::AddTwoIntegers_Response::default())
  }
}

impl rosidl_runtime_rs::Message for AddTwoIntegers_Response {
  type RmwMsg = super::srv::rmw::AddTwoIntegers_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        total: msg.total,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      total: msg.total,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      total: msg.total,
    }
  }
}






#[link(name = "robot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__robot_interfaces__srv__AddTwoIntegers() -> *const std::ffi::c_void;
}

// Corresponds to robot_interfaces__srv__AddTwoIntegers
#[allow(missing_docs, non_camel_case_types)]
pub struct AddTwoIntegers;

impl rosidl_runtime_rs::Service for AddTwoIntegers {
    type Request = AddTwoIntegers_Request;
    type Response = AddTwoIntegers_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__robot_interfaces__srv__AddTwoIntegers() }
    }
}


