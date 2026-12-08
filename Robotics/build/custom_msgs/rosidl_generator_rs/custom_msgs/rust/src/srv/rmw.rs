#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



#[link(name = "custom_msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__custom_msgs__srv__MyTime_Request() -> *const std::ffi::c_void;
}

#[link(name = "custom_msgs__rosidl_generator_c")]
extern "C" {
    fn custom_msgs__srv__MyTime_Request__init(msg: *mut MyTime_Request) -> bool;
    fn custom_msgs__srv__MyTime_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MyTime_Request>, size: usize) -> bool;
    fn custom_msgs__srv__MyTime_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MyTime_Request>);
    fn custom_msgs__srv__MyTime_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MyTime_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MyTime_Request>) -> bool;
}

// Corresponds to custom_msgs__srv__MyTime_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MyTime_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub array: rosidl_runtime_rs::Sequence<i32>,

}



impl Default for MyTime_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !custom_msgs__srv__MyTime_Request__init(&mut msg as *mut _) {
        panic!("Call to custom_msgs__srv__MyTime_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MyTime_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { custom_msgs__srv__MyTime_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { custom_msgs__srv__MyTime_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { custom_msgs__srv__MyTime_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MyTime_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MyTime_Request where Self: Sized {
  const TYPE_NAME: &'static str = "custom_msgs/srv/MyTime_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__custom_msgs__srv__MyTime_Request() }
  }
}


#[link(name = "custom_msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__custom_msgs__srv__MyTime_Response() -> *const std::ffi::c_void;
}

#[link(name = "custom_msgs__rosidl_generator_c")]
extern "C" {
    fn custom_msgs__srv__MyTime_Response__init(msg: *mut MyTime_Response) -> bool;
    fn custom_msgs__srv__MyTime_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MyTime_Response>, size: usize) -> bool;
    fn custom_msgs__srv__MyTime_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MyTime_Response>);
    fn custom_msgs__srv__MyTime_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MyTime_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MyTime_Response>) -> bool;
}

// Corresponds to custom_msgs__srv__MyTime_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MyTime_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub average: i32,

}



impl Default for MyTime_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !custom_msgs__srv__MyTime_Response__init(&mut msg as *mut _) {
        panic!("Call to custom_msgs__srv__MyTime_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MyTime_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { custom_msgs__srv__MyTime_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { custom_msgs__srv__MyTime_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { custom_msgs__srv__MyTime_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MyTime_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MyTime_Response where Self: Sized {
  const TYPE_NAME: &'static str = "custom_msgs/srv/MyTime_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__custom_msgs__srv__MyTime_Response() }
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


