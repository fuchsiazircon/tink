# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.


# CC Library : hybrid_config
# CC Library : hybrid_config
add_library(tink_cc_hybrid_hybrid_config hybrid_config.h hybrid_config.cc)
tink_export_hdrs(hybrid_config.h)
add_dependencies(
  tink_cc_hybrid_hybrid_config
  tink_cc_hybrid_hybrid_decrypt_catalogue
  tink_cc_hybrid_hybrid_encrypt_catalogue
  tink_cc_config
  tink_cc_aead_aead_config
  tink_cc_util_status
  tink_proto_config_lib
)
target_link_libraries(
  tink_cc_hybrid_hybrid_config
  tink_cc_hybrid_hybrid_decrypt_catalogue
  tink_cc_hybrid_hybrid_encrypt_catalogue
  tink_cc_config
  tink_cc_aead_aead_config
  tink_cc_util_status
  tink_proto_config_lib
  absl::memory
)

# CC Library : hybrid_decrypt_wrapper
# CC Library : hybrid_decrypt_wrapper
add_library(
  tink_cc_hybrid_hybrid_decrypt_wrapper
  hybrid_decrypt_wrapper.h
  hybrid_decrypt_wrapper.cc
)
tink_export_hdrs(hybrid_decrypt_wrapper.h)
add_dependencies(
  tink_cc_hybrid_hybrid_decrypt_wrapper
  tink_cc_crypto_format
  tink_cc_hybrid_decrypt
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_hybrid_hybrid_decrypt_wrapper
  tink_cc_crypto_format
  tink_cc_hybrid_decrypt
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::strings
)

# CC Library : hybrid_encrypt_wrapper
# CC Library : hybrid_encrypt_wrapper
add_library(
  tink_cc_hybrid_hybrid_encrypt_wrapper
  hybrid_encrypt_wrapper.h
  hybrid_encrypt_wrapper.cc
)
tink_export_hdrs(hybrid_encrypt_wrapper.h)
add_dependencies(
  tink_cc_hybrid_hybrid_encrypt_wrapper
  tink_cc_crypto_format
  tink_cc_hybrid_encrypt
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_hybrid_hybrid_encrypt_wrapper
  tink_cc_crypto_format
  tink_cc_hybrid_encrypt
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::strings
)

# CC Library : hybrid_decrypt_catalogue
# CC Library : hybrid_decrypt_catalogue
add_library(
  tink_cc_hybrid_hybrid_decrypt_catalogue
  hybrid_decrypt_catalogue.h
  hybrid_decrypt_catalogue.cc
)
tink_export_hdrs(hybrid_decrypt_catalogue.h)
add_dependencies(
  tink_cc_hybrid_hybrid_decrypt_catalogue
  tink_cc_hybrid_ecies_aead_hkdf_private_key_manager
  tink_cc_catalogue
  tink_cc_hybrid_decrypt
  tink_cc_key_manager
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_hybrid_hybrid_decrypt_catalogue
  tink_cc_hybrid_ecies_aead_hkdf_private_key_manager
  tink_cc_catalogue
  tink_cc_hybrid_decrypt
  tink_cc_key_manager
  tink_cc_util_status
  tink_cc_util_statusor
)

# CC Library : hybrid_decrypt_factory
# CC Library : hybrid_decrypt_factory
add_library(
  tink_cc_hybrid_hybrid_decrypt_factory
  hybrid_decrypt_factory.h
  hybrid_decrypt_factory.cc
)
tink_export_hdrs(hybrid_decrypt_factory.h)
add_dependencies(
  tink_cc_hybrid_hybrid_decrypt_factory
  tink_cc_hybrid_hybrid_decrypt_wrapper
  tink_cc_hybrid_decrypt
  tink_cc_key_manager
  tink_cc_keyset_handle
  tink_cc_primitive_set
  tink_cc_registry
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_hybrid_hybrid_decrypt_factory
  tink_cc_hybrid_hybrid_decrypt_wrapper
  tink_cc_hybrid_decrypt
  tink_cc_key_manager
  tink_cc_keyset_handle
  tink_cc_primitive_set
  tink_cc_registry
  tink_cc_util_status
  tink_cc_util_statusor
  absl::base
)

# CC Library : hybrid_encrypt_catalogue
# CC Library : hybrid_encrypt_catalogue
add_library(
  tink_cc_hybrid_hybrid_encrypt_catalogue
  hybrid_encrypt_catalogue.h
  hybrid_encrypt_catalogue.cc
)
tink_export_hdrs(hybrid_encrypt_catalogue.h)
add_dependencies(
  tink_cc_hybrid_hybrid_encrypt_catalogue
  tink_cc_hybrid_ecies_aead_hkdf_public_key_manager
  tink_cc_catalogue
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_hybrid_hybrid_encrypt_catalogue
  tink_cc_hybrid_ecies_aead_hkdf_public_key_manager
  tink_cc_catalogue
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_util_status
  tink_cc_util_statusor
)

# CC Library : hybrid_encrypt_factory
# CC Library : hybrid_encrypt_factory
add_library(
  tink_cc_hybrid_hybrid_encrypt_factory
  hybrid_encrypt_factory.h
  hybrid_encrypt_factory.cc
)
tink_export_hdrs(hybrid_encrypt_factory.h)
add_dependencies(
  tink_cc_hybrid_hybrid_encrypt_factory
  tink_cc_hybrid_hybrid_encrypt_wrapper
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_keyset_handle
  tink_cc_primitive_set
  tink_cc_registry
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_hybrid_hybrid_encrypt_factory
  tink_cc_hybrid_hybrid_encrypt_wrapper
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_keyset_handle
  tink_cc_primitive_set
  tink_cc_registry
  tink_cc_util_status
  tink_cc_util_statusor
  absl::base
)

# CC Library : hybrid_key_templates
# CC Library : hybrid_key_templates
add_library(
  tink_cc_hybrid_hybrid_key_templates
  hybrid_key_templates.h
  hybrid_key_templates.cc
)
tink_export_hdrs(hybrid_key_templates.h)
add_dependencies(
  tink_cc_hybrid_hybrid_key_templates
  tink_cc_aead_aead_key_templates
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_hybrid_hybrid_key_templates
  tink_cc_aead_aead_key_templates
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
  absl::strings
)

# CC Library : ecies_aead_hkdf_dem_helper
# CC Library : ecies_aead_hkdf_dem_helper
add_library(
  tink_cc_hybrid_ecies_aead_hkdf_dem_helper
  ecies_aead_hkdf_dem_helper.h
  ecies_aead_hkdf_dem_helper.cc
)
tink_export_hdrs(ecies_aead_hkdf_dem_helper.h)
add_dependencies(
  tink_cc_hybrid_ecies_aead_hkdf_dem_helper
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_registry
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_hybrid_ecies_aead_hkdf_dem_helper
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_registry
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  absl::memory
)

# CC Library : ecies_aead_hkdf_hybrid_decrypt
# CC Library : ecies_aead_hkdf_hybrid_decrypt
add_library(
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_decrypt
  ecies_aead_hkdf_hybrid_decrypt.h
  ecies_aead_hkdf_hybrid_decrypt.cc
)
tink_export_hdrs(ecies_aead_hkdf_hybrid_decrypt.h)
add_dependencies(
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_cc_hybrid_ecies_aead_hkdf_dem_helper
  tink_cc_hybrid_decrypt
  tink_cc_subtle_ec_util
  tink_cc_subtle_ecies_hkdf_recipient_kem_boringssl
  tink_cc_util_enums
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_cc_hybrid_ecies_aead_hkdf_dem_helper
  tink_cc_hybrid_decrypt
  tink_cc_subtle_ec_util
  tink_cc_subtle_ecies_hkdf_recipient_kem_boringssl
  tink_cc_util_enums
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)

# CC Library : ecies_aead_hkdf_hybrid_encrypt
# CC Library : ecies_aead_hkdf_hybrid_encrypt
add_library(
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_encrypt
  ecies_aead_hkdf_hybrid_encrypt.h
  ecies_aead_hkdf_hybrid_encrypt.cc
)
tink_export_hdrs(ecies_aead_hkdf_hybrid_encrypt.h)
add_dependencies(
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_cc_hybrid_ecies_aead_hkdf_dem_helper
  tink_cc_aead
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_registry
  tink_cc_subtle_ecies_hkdf_sender_kem_boringssl
  tink_cc_util_enums
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_cc_hybrid_ecies_aead_hkdf_dem_helper
  tink_cc_aead
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_registry
  tink_cc_subtle_ecies_hkdf_sender_kem_boringssl
  tink_cc_util_enums
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)

# CC Library : ecies_aead_hkdf_private_key_manager
# CC Library : ecies_aead_hkdf_private_key_manager
add_library(
  tink_cc_hybrid_ecies_aead_hkdf_private_key_manager
  ecies_aead_hkdf_private_key_manager.h
  ecies_aead_hkdf_private_key_manager.cc
)
tink_export_hdrs(ecies_aead_hkdf_private_key_manager.h)
add_dependencies(
  tink_cc_hybrid_ecies_aead_hkdf_private_key_manager
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_cc_hybrid_ecies_aead_hkdf_public_key_manager
  tink_cc_hybrid_decrypt
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_enums
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_hybrid_ecies_aead_hkdf_private_key_manager
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_cc_hybrid_ecies_aead_hkdf_public_key_manager
  tink_cc_hybrid_decrypt
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_enums
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
  absl::memory
  absl::strings
)

# CC Library : ecies_aead_hkdf_public_key_manager
# CC Library : ecies_aead_hkdf_public_key_manager
add_library(
  tink_cc_hybrid_ecies_aead_hkdf_public_key_manager
  ecies_aead_hkdf_public_key_manager.h
  ecies_aead_hkdf_public_key_manager.cc
)
tink_export_hdrs(ecies_aead_hkdf_public_key_manager.h)
add_dependencies(
  tink_cc_hybrid_ecies_aead_hkdf_public_key_manager
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_registry
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_hybrid_ecies_aead_hkdf_public_key_manager
  tink_cc_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_core_key_manager_base
  tink_cc_registry
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)

