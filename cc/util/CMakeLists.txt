# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.


# CC Library : constants
# CC Library : constants
add_library(tink_cc_util_constants constants.h constants.cc)
tink_export_hdrs(constants.h)
target_link_libraries(tink_cc_util_constants absl::base)

# CC Library : errors
# CC Library : errors
add_library(tink_cc_util_errors errors.h errors.cc)
tink_export_hdrs(errors.h)
add_dependencies(tink_cc_util_errors tink_cc_util_status)
target_link_libraries(tink_cc_util_errors tink_cc_util_status)

# CC Library : enums
# CC Library : enums
add_library(tink_cc_util_enums enums.h enums.cc)
tink_export_hdrs(enums.h)
add_dependencies(
  tink_cc_util_enums
  tink_cc_subtle_common_enums
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_util_enums
  tink_cc_subtle_common_enums
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
  absl::strings
)

# CC Library : status
# CC Library : status
add_library(tink_cc_util_status status.h status.cc)
tink_export_hdrs(status.h)

# CC Library : statusor
# CC Library : statusor
add_library(tink_cc_util_statusor statusor.h statusor.h)
tink_export_hdrs(statusor.h)
add_dependencies(tink_cc_util_statusor tink_cc_util_status)
target_link_libraries(tink_cc_util_statusor tink_cc_util_status)

# CC Library : validation
# CC Library : validation
add_library(tink_cc_util_validation validation.h validation.cc)
tink_export_hdrs(validation.h)
add_dependencies(
  tink_cc_util_validation
  tink_cc_util_errors
  tink_cc_util_status
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_util_validation
  tink_cc_util_errors
  tink_cc_util_status
  tink_proto_tink_lib
)

# CC Library : protobuf_helper
# CC Library : protobuf_helper
add_library(tink_cc_util_protobuf_helper protobuf_helper.h)
set_target_properties(
  tink_cc_util_protobuf_helper
  PROPERTIES
  LINKER_LANGUAGE
  CXX
)
tink_export_hdrs(protobuf_helper.h)
target_link_libraries(tink_cc_util_protobuf_helper protobuf_lite)

