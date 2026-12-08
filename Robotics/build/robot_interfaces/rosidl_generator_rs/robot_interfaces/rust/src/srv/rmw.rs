#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



#[link(name = "robot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__robot_interfaces__srv__AddTwoIntegers_Request() -> *const std::ffi::c_void;
}

#[link(name = "robot_interfaces__rosidl_generator_c")]
extern "C" {
    fn robot_interfaces__srv__AddTwoIntegers_Request__init(msg: *mut AddTwoIntegers_Request) -> bool;
    fn robot_interfaces__srv__AddTwoIntegers_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<AddTwoIntegers_Request>, size: usize) -> bool;
    fn robot_interfaces__srv__AddTwoIntegers_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<AddTwoIntegers_Request>);
    fn robot_interfaces__srv__AddTwoIntegers_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<AddTwoIntegers_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<AddTwoIntegers_Request>) -> bool;
}

// Corresponds to robot_interfaces__srv__AddTwoIntegers_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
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
    unsafe {
      let mut msg = std::mem::zeroed();
      if !robot_interfaces__srv__AddTwoIntegers_Request__init(&mut msg as *mut _) {
        panic!("Call to robot_interfaces__srv__AddTwoIntegers_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for AddTwoIntegers_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { robot_interfaces__srv__AddTwoIntegers_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { robot_interfaces__srv__AddTwoIntegers_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { robot_interfaces__srv__AddTwoIntegers_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for AddTwoIntegers_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for AddTwoIntegers_Request where Self: Sized {
  const TYPE_NAME: &'static str = "robot_interfaces/srv/AddTwoIntegers_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__robot_interfaces__srv__AddTwoIntegers_Request() }
  }
}


#[link(name = "robot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__robot_interfaces__srv__AddTwoIntegers_Response() -> *const std::ffi::c_void;
}

#[link(name = "robot_interfaces__rosidl_generator_c")]
extern "C" {
    fn robot_interfaces__srv__AddTwoIntegers_Response__init(msg: *mut AddTwoIntegers_Response) -> bool;
    fn robot_interfaces__srv__AddTwoIntegers_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<AddTwoIntegers_Response>, size: usize) -> bool;
    fn robot_interfaces__srv__AddTwoIntegers_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<AddTwoIntegers_Response>);
    fn robot_interfaces__srv__AddTwoIntegers_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<AddTwoIntegers_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<AddTwoIntegers_Response>) -> bool;
}

// Corresponds to robot_interfaces__srv__AddTwoIntegers_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct AddTwoIntegers_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub total: i64,

}



impl Default for AddTwoIntegers_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !robot_interfaces__srv__AddTwoIntegers_Response__init(&mut msg as *mut _) {
        panic!("Call to robot_interfaces__srv__AddTwoIntegers_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for AddTwoIntegers_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { robot_interfaces__srv__AddTwoIntegers_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { robot_interfaces__srv__AddTwoIntegers_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { robot_interfaces__srv__AddTwoIntegers_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for AddTwoIntegers_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for AddTwoIntegers_Response where Self: Sized {
  const TYPE_NAME: &'static str = "robot_interfaces/srv/AddTwoIntegers_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__robot_interfaces__srv__AddTwoIntegers_Response() }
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


