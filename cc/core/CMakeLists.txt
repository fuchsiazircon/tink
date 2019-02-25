# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.


# CC Library : registry_impl
# CC Library : registry_impl
add_library(tink_cc_core_registry_impl registry_impl.h registry_impl.cc)
tink_export_hdrs(registry_impl.h)
add_dependencies(
  tink_cc_core_registry_impl
  tink_cc_catalogue
  tink_cc_key_manager
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_core_registry_impl
  tink_cc_catalogue
  tink_cc_key_manager
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_tink_lib
  absl::base
  absl::strings
  absl::synchronization
)

# CC Library : key_manager_base
# CC Library : key_manager_base
add_library(tink_cc_core_key_manager_base key_manager_base.h)
set_target_properties(
  tink_cc_core_key_manager_base
  PROPERTIES
  LINKER_LANGUAGE
  CXX
)
tink_export_hdrs(key_manager_base.h)
add_dependencies(
  tink_cc_core_key_manager_base
  tink_cc_key_manager
  tink_cc_util_constants
  tink_cc_util_errors
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_core_key_manager_base
  tink_cc_key_manager
  tink_cc_util_constants
  tink_cc_util_errors
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::base
  absl::memory
  absl::strings
)

