# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_registry_impl'
add_library(tink_registry_impl registry_impl.cc registry_impl.h)
tink_export_hdrs(registry_impl.h)
add_dependencies(
  tink_registry_impl
  tink_catalogue
  tink_key_manager
  tink_primitive_set
  tink_primitive_wrapper
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_tink_lib
)
target_link_libraries(
  tink_registry_impl
  tink_catalogue
  tink_key_manager
  tink_primitive_set
  tink_primitive_wrapper
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_tink_lib
  absl::base
  absl::strings
  absl::synchronization
)

# Library: 'tink_key_manager_base'
add_library(tink_key_manager_base key_manager_base.h)
set_target_properties(tink_key_manager_base PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(key_manager_base.h)
add_dependencies(
  tink_key_manager_base
  tink_key_manager
  tink_util_constants
  tink_util_errors
  tink_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_key_manager_base
  tink_key_manager
  tink_util_constants
  tink_util_errors
  tink_util_statusor
  tink_proto_tink_lib
  absl::base
  absl::memory
  absl::strings
)
