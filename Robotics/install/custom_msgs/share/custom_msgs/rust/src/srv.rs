#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};




// Corresponds to custom_msgs__srv__MyTime_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MyTime_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub array: Vec<i32>,

}



impl Default for MyTime_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MyTime_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MyTime_Request {
  type RmwMsg = super::srv::rmw::MyTime_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        array: msg.array.into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        array: msg.array.as_slice().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      array: msg.array
          .into_iter()
          .collect(),
    }
  }
}


// Corresponds to custom_msgs__srv__MyTime_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MyTime_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub average: i32,

}



impl Default for MyTime_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MyTime_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MyTime_Response {
  type RmwMsg = super::srv::rmw::MyTime_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        average: msg.average,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      average: msg.average,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      average: msg.average,
    }
  }
}






#[link(name = "custom_msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__custom_msgs__srv__MyTime() -> *const std::ffi::c_void;
}

// Corresponds to custom_msgs__srv__MyTime
#[allow(missing_docs, non_camel_case_types)]
pub struct MyTime;

impl rosidl_runtime_rs::Service for MyTime {
    type Request = MyTime_Request;
    type Response = MyTime_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__custom_msgs__srv__MyTime() }
    }
}


