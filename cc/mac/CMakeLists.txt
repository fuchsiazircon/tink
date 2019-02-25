# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.


# CC Library : mac_wrapper
# CC Library : mac_wrapper
add_library(tink_cc_mac_mac_wrapper mac_wrapper.h mac_wrapper.cc)
tink_export_hdrs(mac_wrapper.h)
add_dependencies(
  tink_cc_mac_mac_wrapper
  tink_cc_crypto_format
  tink_cc_mac
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_mac_mac_wrapper
  tink_cc_crypto_format
  tink_cc_mac
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
)

# CC Library : mac_config
# CC Library : mac_config
add_library(tink_cc_mac_mac_config mac_config.h mac_config.cc)
tink_export_hdrs(mac_config.h)
add_dependencies(
  tink_cc_mac_mac_config
  tink_cc_mac_mac_catalogue
  tink_cc_config
  tink_cc_util_status
  tink_proto_config_lib
)
target_link_libraries(
  tink_cc_mac_mac_config
  tink_cc_mac_mac_catalogue
  tink_cc_config
  tink_cc_util_status
  tink_proto_config_lib
  absl::memory
)

# CC Library : mac_catalogue
# CC Library : mac_catalogue
add_library(tink_cc_mac_mac_catalogue mac_catalogue.h mac_catalogue.cc)
tink_export_hdrs(mac_catalogue.h)
add_dependencies(
  tink_cc_mac_mac_catalogue
  tink_cc_mac_hmac_key_manager
  tink_cc_catalogue
  tink_cc_util_status
)
target_link_libraries(
  tink_cc_mac_mac_catalogue
  tink_cc_mac_hmac_key_manager
  tink_cc_catalogue
  tink_cc_util_status
)

# CC Library : hmac_key_manager
# CC Library : hmac_key_manager
add_library(tink_cc_mac_hmac_key_manager hmac_key_manager.h hmac_key_manager.cc)
tink_export_hdrs(hmac_key_manager.h)
add_dependencies(
  tink_cc_mac_hmac_key_manager
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_mac
  tink_cc_subtle_hmac_boringssl
  tink_cc_subtle_random
  tink_cc_util_enums
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_mac_hmac_key_manager
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_mac
  tink_cc_subtle_hmac_boringssl
  tink_cc_subtle_random
  tink_cc_util_enums
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
)

