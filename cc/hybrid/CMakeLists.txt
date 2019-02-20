# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_hybrid_hybrid_config'
add_library(tink_hybrid_hybrid_config hybrid_config.cc hybrid_config.h)
tink_export_hdrs(hybrid_config.h)
add_dependencies(
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_decrypt_catalogue
  tink_hybrid_hybrid_encrypt_catalogue
  tink_config
  tink_aead_aead_config
  tink_util_status
  tink_proto_config_lib
)
target_link_libraries(
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_decrypt_catalogue
  tink_hybrid_hybrid_encrypt_catalogue
  tink_config
  tink_aead_aead_config
  tink_util_status
  tink_proto_config_lib
  absl::memory
)

# Library: 'tink_hybrid_hybrid_decrypt_wrapper'
add_library(tink_hybrid_hybrid_decrypt_wrapper hybrid_decrypt_wrapper.cc hybrid_decrypt_wrapper.h)
tink_export_hdrs(hybrid_decrypt_wrapper.h)
add_dependencies(
  tink_hybrid_hybrid_decrypt_wrapper
  tink_crypto_format
  tink_hybrid_decrypt
  tink_primitive_set
  tink_primitive_wrapper
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_hybrid_hybrid_decrypt_wrapper
  tink_crypto_format
  tink_hybrid_decrypt
  tink_primitive_set
  tink_primitive_wrapper
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
  absl::strings
)

# Library: 'tink_hybrid_hybrid_encrypt_wrapper'
add_library(tink_hybrid_hybrid_encrypt_wrapper hybrid_encrypt_wrapper.cc hybrid_encrypt_wrapper.h)
tink_export_hdrs(hybrid_encrypt_wrapper.h)
add_dependencies(
  tink_hybrid_hybrid_encrypt_wrapper
  tink_crypto_format
  tink_hybrid_encrypt
  tink_primitive_set
  tink_primitive_wrapper
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_hybrid_hybrid_encrypt_wrapper
  tink_crypto_format
  tink_hybrid_encrypt
  tink_primitive_set
  tink_primitive_wrapper
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
  absl::strings
)

# Library: 'tink_hybrid_hybrid_decrypt_catalogue'
add_library(tink_hybrid_hybrid_decrypt_catalogue hybrid_decrypt_catalogue.cc hybrid_decrypt_catalogue.h)
tink_export_hdrs(hybrid_decrypt_catalogue.h)
add_dependencies(
  tink_hybrid_hybrid_decrypt_catalogue
  tink_hybrid_ecies_aead_hkdf_private_key_manager
  tink_catalogue
  tink_hybrid_decrypt
  tink_key_manager
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_hybrid_hybrid_decrypt_catalogue
  tink_hybrid_ecies_aead_hkdf_private_key_manager
  tink_catalogue
  tink_hybrid_decrypt
  tink_key_manager
  tink_util_status
  tink_util_statusor
)

# Library: 'tink_hybrid_hybrid_decrypt_factory'
add_library(tink_hybrid_hybrid_decrypt_factory hybrid_decrypt_factory.cc hybrid_decrypt_factory.h)
tink_export_hdrs(hybrid_decrypt_factory.h)
add_dependencies(
  tink_hybrid_hybrid_decrypt_factory
  tink_hybrid_hybrid_decrypt_wrapper
  tink_hybrid_decrypt
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_hybrid_hybrid_decrypt_factory
  tink_hybrid_hybrid_decrypt_wrapper
  tink_hybrid_decrypt
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
  absl::base:core_headers
)

# Library: 'tink_hybrid_hybrid_encrypt_catalogue'
add_library(tink_hybrid_hybrid_encrypt_catalogue hybrid_encrypt_catalogue.cc hybrid_encrypt_catalogue.h)
tink_export_hdrs(hybrid_encrypt_catalogue.h)
add_dependencies(
  tink_hybrid_hybrid_encrypt_catalogue
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_catalogue
  tink_hybrid_encrypt
  tink_key_manager
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_hybrid_hybrid_encrypt_catalogue
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_catalogue
  tink_hybrid_encrypt
  tink_key_manager
  tink_util_status
  tink_util_statusor
)

# Library: 'tink_hybrid_hybrid_encrypt_factory'
add_library(tink_hybrid_hybrid_encrypt_factory hybrid_encrypt_factory.cc hybrid_encrypt_factory.h)
tink_export_hdrs(hybrid_encrypt_factory.h)
add_dependencies(
  tink_hybrid_hybrid_encrypt_factory
  tink_hybrid_hybrid_encrypt_wrapper
  tink_hybrid_encrypt
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_hybrid_hybrid_encrypt_factory
  tink_hybrid_hybrid_encrypt_wrapper
  tink_hybrid_encrypt
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
  absl::base:core_headers
)

# Library: 'tink_hybrid_hybrid_key_templates'
add_library(tink_hybrid_hybrid_key_templates hybrid_key_templates.cc hybrid_key_templates.h)
tink_export_hdrs(hybrid_key_templates.h)
add_dependencies(
  tink_hybrid_hybrid_key_templates
  tink_aead_aead_key_templates
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_hybrid_hybrid_key_templates
  tink_aead_aead_key_templates
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
  absl::strings
)

# Library: 'tink_hybrid_ecies_aead_hkdf_dem_helper'
add_library(tink_hybrid_ecies_aead_hkdf_dem_helper ecies_aead_hkdf_dem_helper.cc ecies_aead_hkdf_dem_helper.h)
tink_export_hdrs(ecies_aead_hkdf_dem_helper.h)
add_dependencies(
  tink_hybrid_ecies_aead_hkdf_dem_helper
  tink_aead
  tink_key_manager
  tink_registry
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_hybrid_ecies_aead_hkdf_dem_helper
  tink_aead
  tink_key_manager
  tink_registry
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  absl::memory
)

# Library: 'tink_hybrid_ecies_aead_hkdf_hybrid_decrypt'
add_library(tink_hybrid_ecies_aead_hkdf_hybrid_decrypt ecies_aead_hkdf_hybrid_decrypt.cc ecies_aead_hkdf_hybrid_decrypt.h)
tink_export_hdrs(ecies_aead_hkdf_hybrid_decrypt.h)
add_dependencies(
  tink_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_hybrid_ecies_aead_hkdf_dem_helper
  tink_hybrid_decrypt
  tink_subtle_ec_util
  tink_subtle_ecies_hkdf_recipient_kem_boringssl
  tink_util_enums
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_hybrid_ecies_aead_hkdf_dem_helper
  tink_hybrid_decrypt
  tink_subtle_ec_util
  tink_subtle_ecies_hkdf_recipient_kem_boringssl
  tink_util_enums
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)

# Library: 'tink_hybrid_ecies_aead_hkdf_hybrid_encrypt'
add_library(tink_hybrid_ecies_aead_hkdf_hybrid_encrypt ecies_aead_hkdf_hybrid_encrypt.cc ecies_aead_hkdf_hybrid_encrypt.h)
tink_export_hdrs(ecies_aead_hkdf_hybrid_encrypt.h)
add_dependencies(
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_hybrid_ecies_aead_hkdf_dem_helper
  tink_aead
  tink_hybrid_encrypt
  tink_key_manager
  tink_registry
  tink_subtle_ecies_hkdf_sender_kem_boringssl
  tink_util_enums
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_hybrid_ecies_aead_hkdf_dem_helper
  tink_aead
  tink_hybrid_encrypt
  tink_key_manager
  tink_registry
  tink_subtle_ecies_hkdf_sender_kem_boringssl
  tink_util_enums
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)

# Library: 'tink_hybrid_ecies_aead_hkdf_private_key_manager'
add_library(tink_hybrid_ecies_aead_hkdf_private_key_manager ecies_aead_hkdf_private_key_manager.cc ecies_aead_hkdf_private_key_manager.h)
tink_export_hdrs(ecies_aead_hkdf_private_key_manager.h)
add_dependencies(
  tink_hybrid_ecies_aead_hkdf_private_key_manager
  tink_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_decrypt
  tink_key_manager
  tink_key_manager_base
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_hybrid_ecies_aead_hkdf_private_key_manager
  tink_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_decrypt
  tink_key_manager
  tink_key_manager_base
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
  absl::memory
  absl::strings
)

# Library: 'tink_hybrid_ecies_aead_hkdf_public_key_manager'
add_library(tink_hybrid_ecies_aead_hkdf_public_key_manager ecies_aead_hkdf_public_key_manager.cc ecies_aead_hkdf_public_key_manager.h)
tink_export_hdrs(ecies_aead_hkdf_public_key_manager.h)
add_dependencies(
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_hybrid_encrypt
  tink_key_manager
  tink_key_manager_base
  tink_registry
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_hybrid_encrypt
  tink_key_manager
  tink_key_manager_base
  tink_registry
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)

# Test Binary: 'tink_hybrid_hybrid_config_test'
add_executable(tink_hybrid_hybrid_config_test hybrid_config_test.cc)
add_dependencies(
  tink_hybrid_hybrid_config_test
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_key_templates
  tink_catalogue
  tink_config
  tink_hybrid_decrypt
  tink_hybrid_encrypt
  tink_keyset_handle
  tink_registry
  tink_util_status
  tink_util_test_matchers
  tink_util_test_util
)
add_dependencies(tink_hybrid_hybrid_config_test build_external_projects)
target_link_libraries(
  tink_hybrid_hybrid_config_test
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_key_templates
  tink_catalogue
  tink_config
  tink_hybrid_decrypt
  tink_hybrid_encrypt
  tink_keyset_handle
  tink_registry
  tink_util_status
  tink_util_test_matchers
  tink_util_test_util
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_hybrid_decrypt_wrapper_test'
add_executable(tink_hybrid_hybrid_decrypt_wrapper_test hybrid_decrypt_wrapper_test.cc)
add_dependencies(
  tink_hybrid_hybrid_decrypt_wrapper_test
  tink_hybrid_hybrid_decrypt_wrapper
  tink_hybrid_decrypt
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
)
add_dependencies(tink_hybrid_hybrid_decrypt_wrapper_test build_external_projects)
target_link_libraries(
  tink_hybrid_hybrid_decrypt_wrapper_test
  tink_hybrid_hybrid_decrypt_wrapper
  tink_hybrid_decrypt
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_hybrid_encrypt_wrapper_test'
add_executable(tink_hybrid_hybrid_encrypt_wrapper_test hybrid_encrypt_wrapper_test.cc)
add_dependencies(
  tink_hybrid_hybrid_encrypt_wrapper_test
  tink_hybrid_hybrid_encrypt_wrapper
  tink_hybrid_encrypt
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
)
add_dependencies(tink_hybrid_hybrid_encrypt_wrapper_test build_external_projects)
target_link_libraries(
  tink_hybrid_hybrid_encrypt_wrapper_test
  tink_hybrid_hybrid_encrypt_wrapper
  tink_hybrid_encrypt
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_hybrid_decrypt_catalogue_test'
add_executable(tink_hybrid_hybrid_decrypt_catalogue_test hybrid_decrypt_catalogue_test.cc)
add_dependencies(
  tink_hybrid_hybrid_decrypt_catalogue_test
  tink_hybrid_hybrid_decrypt_catalogue
  tink_catalogue
  tink_hybrid_decrypt
  tink_util_status
  tink_util_statusor
)
add_dependencies(tink_hybrid_hybrid_decrypt_catalogue_test build_external_projects)
target_link_libraries(
  tink_hybrid_hybrid_decrypt_catalogue_test
  tink_hybrid_hybrid_decrypt_catalogue
  tink_catalogue
  tink_hybrid_decrypt
  tink_util_status
  tink_util_statusor
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_hybrid_decrypt_factory_test'
add_executable(tink_hybrid_hybrid_decrypt_factory_test hybrid_decrypt_factory_test.cc)
add_dependencies(
  tink_hybrid_hybrid_decrypt_factory_test
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_decrypt_factory
  tink_config
  tink_hybrid_decrypt
  tink_hybrid_encrypt
  tink_keyset_handle
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
add_dependencies(tink_hybrid_hybrid_decrypt_factory_test build_external_projects)
target_link_libraries(
  tink_hybrid_hybrid_decrypt_factory_test
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_decrypt_factory
  tink_config
  tink_hybrid_decrypt
  tink_hybrid_encrypt
  tink_keyset_handle
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
  absl::memory
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_hybrid_encrypt_catalogue_test'
add_executable(tink_hybrid_hybrid_encrypt_catalogue_test hybrid_encrypt_catalogue_test.cc)
add_dependencies(
  tink_hybrid_hybrid_encrypt_catalogue_test
  tink_hybrid_hybrid_encrypt_catalogue
  tink_catalogue
  tink_hybrid_encrypt
  tink_util_status
  tink_util_statusor
)
add_dependencies(tink_hybrid_hybrid_encrypt_catalogue_test build_external_projects)
target_link_libraries(
  tink_hybrid_hybrid_encrypt_catalogue_test
  tink_hybrid_hybrid_encrypt_catalogue
  tink_catalogue
  tink_hybrid_encrypt
  tink_util_status
  tink_util_statusor
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_hybrid_encrypt_factory_test'
add_executable(tink_hybrid_hybrid_encrypt_factory_test hybrid_encrypt_factory_test.cc)
add_dependencies(
  tink_hybrid_hybrid_encrypt_factory_test
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_encrypt_factory
  tink_config
  tink_hybrid_encrypt
  tink_keyset_handle
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
add_dependencies(tink_hybrid_hybrid_encrypt_factory_test build_external_projects)
target_link_libraries(
  tink_hybrid_hybrid_encrypt_factory_test
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_encrypt_factory
  tink_config
  tink_hybrid_encrypt
  tink_keyset_handle
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_hybrid_key_templates_test'
add_executable(tink_hybrid_hybrid_key_templates_test hybrid_key_templates_test.cc)
add_dependencies(
  tink_hybrid_hybrid_key_templates_test
  tink_hybrid_ecies_aead_hkdf_private_key_manager
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_key_templates
  tink_aead_aead_key_templates
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
add_dependencies(tink_hybrid_hybrid_key_templates_test build_external_projects)
target_link_libraries(
  tink_hybrid_hybrid_key_templates_test
  tink_hybrid_ecies_aead_hkdf_private_key_manager
  tink_hybrid_hybrid_config
  tink_hybrid_hybrid_key_templates
  tink_aead_aead_key_templates
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_ecies_aead_hkdf_hybrid_decrypt_test'
add_executable(tink_hybrid_ecies_aead_hkdf_hybrid_decrypt_test ecies_aead_hkdf_hybrid_decrypt_test.cc)
add_dependencies(
  tink_hybrid_ecies_aead_hkdf_hybrid_decrypt_test
  tink_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_hybrid_decrypt
  tink_aead_aes_gcm_key_manager
  tink_subtle_random
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
)
add_dependencies(tink_hybrid_ecies_aead_hkdf_hybrid_decrypt_test build_external_projects)
target_link_libraries(
  tink_hybrid_ecies_aead_hkdf_hybrid_decrypt_test
  tink_hybrid_ecies_aead_hkdf_hybrid_decrypt
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_hybrid_decrypt
  tink_aead_aes_gcm_key_manager
  tink_subtle_random
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  absl::memory
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_ecies_aead_hkdf_hybrid_encrypt_test'
add_executable(tink_hybrid_ecies_aead_hkdf_hybrid_encrypt_test ecies_aead_hkdf_hybrid_encrypt_test.cc)
add_dependencies(
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt_test
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_hybrid_encrypt
  tink_registry
  tink_aead_aes_gcm_key_manager
  tink_subtle_random
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
)
add_dependencies(tink_hybrid_ecies_aead_hkdf_hybrid_encrypt_test build_external_projects)
target_link_libraries(
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt_test
  tink_hybrid_ecies_aead_hkdf_hybrid_encrypt
  tink_hybrid_encrypt
  tink_registry
  tink_aead_aes_gcm_key_manager
  tink_subtle_random
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  absl::memory
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_ecies_aead_hkdf_private_key_manager_test'
add_executable(tink_hybrid_ecies_aead_hkdf_private_key_manager_test ecies_aead_hkdf_private_key_manager_test.cc)
add_dependencies(
  tink_hybrid_ecies_aead_hkdf_private_key_manager_test
  tink_hybrid_ecies_aead_hkdf_private_key_manager
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_hybrid_key_templates
  tink_hybrid_decrypt
  tink_aead_aead_key_templates
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_aead_aes_gcm_key_manager
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
add_dependencies(tink_hybrid_ecies_aead_hkdf_private_key_manager_test build_external_projects)
target_link_libraries(
  tink_hybrid_ecies_aead_hkdf_private_key_manager_test
  tink_hybrid_ecies_aead_hkdf_private_key_manager
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_hybrid_key_templates
  tink_hybrid_decrypt
  tink_aead_aead_key_templates
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_aead_aes_gcm_key_manager
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_hybrid_ecies_aead_hkdf_public_key_manager_test'
add_executable(tink_hybrid_ecies_aead_hkdf_public_key_manager_test ecies_aead_hkdf_public_key_manager_test.cc)
add_dependencies(
  tink_hybrid_ecies_aead_hkdf_public_key_manager_test
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_encrypt
  tink_registry
  tink_aead_aes_gcm_key_manager
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
)
add_dependencies(tink_hybrid_ecies_aead_hkdf_public_key_manager_test build_external_projects)
target_link_libraries(
  tink_hybrid_ecies_aead_hkdf_public_key_manager_test
  tink_hybrid_ecies_aead_hkdf_public_key_manager
  tink_hybrid_encrypt
  tink_registry
  tink_aead_aes_gcm_key_manager
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_tink_lib
  gtest gtest_main
)

