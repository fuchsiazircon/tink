# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.


# CC Library : aead_wrapper
# CC Library : aead_wrapper
add_library(tink_cc_aead_aead_wrapper aead_wrapper.h aead_wrapper.cc)
tink_export_hdrs(aead_wrapper.h)
add_dependencies(
  tink_cc_aead_aead_wrapper
  tink_cc_aead
  tink_cc_crypto_format
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_registry
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_aead_aead_wrapper
  tink_cc_aead
  tink_cc_crypto_format
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_registry
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::strings
)

# CC Library : aead_catalogue
# CC Library : aead_catalogue
add_library(tink_cc_aead_aead_catalogue aead_catalogue.h aead_catalogue.cc)
tink_export_hdrs(aead_catalogue.h)
add_dependencies(
  tink_cc_aead_aead_catalogue
  tink_cc_aead_aes_ctr_hmac_aead_key_manager
  tink_cc_aead_aes_eax_key_manager
  tink_cc_aead_aes_gcm_key_manager
  tink_cc_aead_xchacha20_poly1305_key_manager
  tink_cc_aead
  tink_cc_catalogue
  tink_cc_key_manager
  tink_cc_util_status
)
target_link_libraries(
  tink_cc_aead_aead_catalogue
  tink_cc_aead_aes_ctr_hmac_aead_key_manager
  tink_cc_aead_aes_eax_key_manager
  tink_cc_aead_aes_gcm_key_manager
  tink_cc_aead_xchacha20_poly1305_key_manager
  tink_cc_aead
  tink_cc_catalogue
  tink_cc_key_manager
  tink_cc_util_status
)

# CC Library : aead_config
# CC Library : aead_config
add_library(tink_cc_aead_aead_config aead_config.h aead_config.cc)
tink_export_hdrs(aead_config.h)
add_dependencies(
  tink_cc_aead_aead_config
  tink_cc_aead_aead_catalogue
  tink_cc_aead_aead_wrapper
  tink_cc_config
  tink_cc_mac_mac_config
  tink_cc_util_status
  tink_proto_config_lib
)
target_link_libraries(
  tink_cc_aead_aead_config
  tink_cc_aead_aead_catalogue
  tink_cc_aead_aead_wrapper
  tink_cc_config
  tink_cc_mac_mac_config
  tink_cc_util_status
  tink_proto_config_lib
  absl::memory
)

# CC Library : aead_key_templates
# CC Library : aead_key_templates
add_library(
  tink_cc_aead_aead_key_templates
  aead_key_templates.h
  aead_key_templates.cc
)
tink_export_hdrs(aead_key_templates.h)
add_dependencies(
  tink_cc_aead_aead_key_templates
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  tink_proto_xchacha20_poly1305_lib
)
target_link_libraries(
  tink_cc_aead_aead_key_templates
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  tink_proto_xchacha20_poly1305_lib
)

# CC Library : aes_eax_key_manager
# CC Library : aes_eax_key_manager
add_library(
  tink_cc_aead_aes_eax_key_manager
  aes_eax_key_manager.h
  aes_eax_key_manager.cc
)
tink_export_hdrs(aes_eax_key_manager.h)
add_dependencies(
  tink_cc_aead_aes_eax_key_manager
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_subtle_aes_eax_boringssl
  tink_cc_subtle_random
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_aead_aes_eax_key_manager
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_subtle_aes_eax_boringssl
  tink_cc_subtle_random
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  absl::base
)

# CC Library : aes_gcm_key_manager
# CC Library : aes_gcm_key_manager
add_library(
  tink_cc_aead_aes_gcm_key_manager
  aes_gcm_key_manager.h
  aes_gcm_key_manager.cc
)
tink_export_hdrs(aes_gcm_key_manager.h)
add_dependencies(
  tink_cc_aead_aes_gcm_key_manager
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_subtle_aes_gcm_boringssl
  tink_cc_subtle_random
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_aead_aes_gcm_key_manager
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_subtle_aes_gcm_boringssl
  tink_cc_subtle_random
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  absl::base
)

# CC Library : aes_ctr_hmac_aead_key_manager
# CC Library : aes_ctr_hmac_aead_key_manager
add_library(
  tink_cc_aead_aes_ctr_hmac_aead_key_manager
  aes_ctr_hmac_aead_key_manager.h
  aes_ctr_hmac_aead_key_manager.cc
)
tink_export_hdrs(aes_ctr_hmac_aead_key_manager.h)
add_dependencies(
  tink_cc_aead_aes_ctr_hmac_aead_key_manager
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_mac
  tink_cc_registry
  tink_cc_subtle_aes_ctr_boringssl
  tink_cc_subtle_encrypt_then_authenticate
  tink_cc_subtle_hmac_boringssl
  tink_cc_subtle_random
  tink_cc_util_enums
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_aead_aes_ctr_hmac_aead_key_manager
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_mac
  tink_cc_registry
  tink_cc_subtle_aes_ctr_boringssl
  tink_cc_subtle_encrypt_then_authenticate
  tink_cc_subtle_hmac_boringssl
  tink_cc_subtle_random
  tink_cc_util_enums
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  absl::base
)

# CC Library : xchacha20_poly1305_key_manager
# CC Library : xchacha20_poly1305_key_manager
add_library(
  tink_cc_aead_xchacha20_poly1305_key_manager
  xchacha20_poly1305_key_manager.h
  xchacha20_poly1305_key_manager.cc
)
tink_export_hdrs(xchacha20_poly1305_key_manager.h)
add_dependencies(
  tink_cc_aead_xchacha20_poly1305_key_manager
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_subtle_random
  tink_cc_subtle_xchacha20_poly1305_boringssl
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_empty_lib
  tink_proto_tink_lib
  tink_proto_xchacha20_poly1305_lib
)
target_link_libraries(
  tink_cc_aead_xchacha20_poly1305_key_manager
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_subtle_random
  tink_cc_subtle_xchacha20_poly1305_boringssl
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_empty_lib
  tink_proto_tink_lib
  tink_proto_xchacha20_poly1305_lib
  absl::strings
)

