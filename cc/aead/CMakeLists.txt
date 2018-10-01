# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_aead_aead_set_wrapper'
add_library(tink_aead_aead_set_wrapper aead_set_wrapper.cc aead_set_wrapper.h)
tink_export_hdrs(aead_set_wrapper.h)
add_dependencies(
  tink_aead_aead_set_wrapper
  tink_aead
  tink_crypto_format
  tink_primitive_set
  tink_util_status
  tink_util_statusor
  tink_subtle_subtle_util_boringssl
  tink_proto_tink_lib
)
target_link_libraries(
  tink_aead_aead_set_wrapper
  tink_aead
  tink_crypto_format
  tink_primitive_set
  tink_util_status
  tink_util_statusor
  tink_subtle_subtle_util_boringssl
  tink_proto_tink_lib
  absl::strings
)

# Library: 'tink_aead_aead_catalogue'
add_library(tink_aead_aead_catalogue aead_catalogue.cc aead_catalogue.h)
tink_export_hdrs(aead_catalogue.h)
add_dependencies(
  tink_aead_aead_catalogue
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_aead_aes_eax_key_manager
  tink_aead_aes_gcm_key_manager
  tink_aead
  tink_catalogue
  tink_key_manager
  tink_util_status
)
target_link_libraries(
  tink_aead_aead_catalogue
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_aead_aes_eax_key_manager
  tink_aead_aes_gcm_key_manager
  tink_aead
  tink_catalogue
  tink_key_manager
  tink_util_status
)

# Library: 'tink_aead_aead_config'
add_library(tink_aead_aead_config aead_config.cc aead_config.h)
tink_export_hdrs(aead_config.h)
add_dependencies(
  tink_aead_aead_config
  tink_aead_aead_catalogue
  tink_config
  tink_mac_mac_config
  tink_util_status
  tink_proto_config_lib
)
target_link_libraries(
  tink_aead_aead_config
  tink_aead_aead_catalogue
  tink_config
  tink_mac_mac_config
  tink_util_status
  tink_proto_config_lib
)

# Library: 'tink_aead_aead_factory'
add_library(tink_aead_aead_factory aead_factory.cc aead_factory.h)
tink_export_hdrs(aead_factory.h)
add_dependencies(
  tink_aead_aead_factory
  tink_aead_aead_set_wrapper
  tink_aead
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_aead_aead_factory
  tink_aead_aead_set_wrapper
  tink_aead
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
)

# Library: 'tink_aead_aead_key_templates'
add_library(tink_aead_aead_key_templates aead_key_templates.cc aead_key_templates.h)
tink_export_hdrs(aead_key_templates.h)
add_dependencies(
  tink_aead_aead_key_templates
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_aead_aead_key_templates
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)

# Library: 'tink_aead_aes_eax_key_manager'
add_library(tink_aead_aes_eax_key_manager aes_eax_key_manager.cc aes_eax_key_manager.h)
tink_export_hdrs(aes_eax_key_manager.h)
add_dependencies(
  tink_aead_aes_eax_key_manager
  tink_aead
  tink_key_manager
  tink_subtle_aes_eax_boringssl
  tink_subtle_random
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_aead_aes_eax_key_manager
  tink_aead
  tink_key_manager
  tink_subtle_aes_eax_boringssl
  tink_subtle_random
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)

# Library: 'tink_aead_aes_gcm_key_manager'
add_library(tink_aead_aes_gcm_key_manager aes_gcm_key_manager.cc aes_gcm_key_manager.h)
tink_export_hdrs(aes_gcm_key_manager.h)
add_dependencies(
  tink_aead_aes_gcm_key_manager
  tink_aead
  tink_key_manager
  tink_subtle_aes_gcm_boringssl
  tink_subtle_random
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_aead_aes_gcm_key_manager
  tink_aead
  tink_key_manager
  tink_subtle_aes_gcm_boringssl
  tink_subtle_random
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)

# Library: 'tink_aead_aes_ctr_hmac_aead_key_manager'
add_library(tink_aead_aes_ctr_hmac_aead_key_manager aes_ctr_hmac_aead_key_manager.cc aes_ctr_hmac_aead_key_manager.h)
tink_export_hdrs(aes_ctr_hmac_aead_key_manager.h)
add_dependencies(
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_aead
  tink_key_manager
  tink_mac
  tink_registry
  tink_subtle_aes_ctr_boringssl
  tink_subtle_encrypt_then_authenticate
  tink_subtle_hmac_boringssl
  tink_subtle_random
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_aead
  tink_key_manager
  tink_mac
  tink_registry
  tink_subtle_aes_ctr_boringssl
  tink_subtle_encrypt_then_authenticate
  tink_subtle_hmac_boringssl
  tink_subtle_random
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)

# Test Binary: 'tink_aead_aead_set_wrapper_test'
add_executable(tink_aead_aead_set_wrapper_test aead_set_wrapper_test.cc)
add_dependencies(
  tink_aead_aead_set_wrapper_test
  tink_aead_aead_set_wrapper
  tink_aead
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
)
add_dependencies(tink_aead_aead_set_wrapper_test build_external_projects)
target_link_libraries(
  tink_aead_aead_set_wrapper_test
  tink_aead_aead_set_wrapper
  tink_aead
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_aead_aead_catalogue_test'
add_executable(tink_aead_aead_catalogue_test aead_catalogue_test.cc)
add_dependencies(
  tink_aead_aead_catalogue_test
  tink_aead_aead_catalogue
  tink_aead_aead_config
  tink_aead
  tink_catalogue
  tink_util_status
  tink_util_statusor
)
add_dependencies(tink_aead_aead_catalogue_test build_external_projects)
target_link_libraries(
  tink_aead_aead_catalogue_test
  tink_aead_aead_catalogue
  tink_aead_aead_config
  tink_aead
  tink_catalogue
  tink_util_status
  tink_util_statusor
  gtest gtest_main
)

# Test Binary: 'tink_aead_aead_config_test'
add_executable(tink_aead_aead_config_test aead_config_test.cc)
add_dependencies(
  tink_aead_aead_config_test
  tink_aead_aead_config
  tink_aead
  tink_catalogue
  tink_config
  tink_registry
  tink_util_status
)
add_dependencies(tink_aead_aead_config_test build_external_projects)
target_link_libraries(
  tink_aead_aead_config_test
  tink_aead_aead_config
  tink_aead
  tink_catalogue
  tink_config
  tink_registry
  tink_util_status
  gtest gtest_main
)

# Test Binary: 'tink_aead_aead_factory_test'
add_executable(tink_aead_aead_factory_test aead_factory_test.cc)
add_dependencies(
  tink_aead_aead_factory_test
  tink_aead_aead_config
  tink_aead_aead_factory
  tink_aead_aes_gcm_key_manager
  tink_aead
  tink_crypto_format
  tink_keyset_handle
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_aes_gcm_lib
  tink_proto_tink_lib
)
add_dependencies(tink_aead_aead_factory_test build_external_projects)
target_link_libraries(
  tink_aead_aead_factory_test
  tink_aead_aead_config
  tink_aead_aead_factory
  tink_aead_aes_gcm_key_manager
  tink_aead
  tink_crypto_format
  tink_keyset_handle
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_aes_gcm_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_aead_aead_key_templates_test'
add_executable(tink_aead_aead_key_templates_test aead_key_templates_test.cc)
add_dependencies(
  tink_aead_aead_key_templates_test
  tink_aead_aead_key_templates
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_aead_aes_eax_key_manager
  tink_aead_aes_gcm_key_manager
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
add_dependencies(tink_aead_aead_key_templates_test build_external_projects)
target_link_libraries(
  tink_aead_aead_key_templates_test
  tink_aead_aead_key_templates
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_aead_aes_eax_key_manager
  tink_aead_aes_gcm_key_manager
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_aead_aes_eax_key_manager_test'
add_executable(tink_aead_aes_eax_key_manager_test aes_eax_key_manager_test.cc)
add_dependencies(
  tink_aead_aes_eax_key_manager_test
  tink_aead_aes_eax_key_manager
  tink_aead
  tink_util_status
  tink_util_statusor
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
add_dependencies(tink_aead_aes_eax_key_manager_test build_external_projects)
target_link_libraries(
  tink_aead_aes_eax_key_manager_test
  tink_aead_aes_eax_key_manager
  tink_aead
  tink_util_status
  tink_util_statusor
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_aead_aes_gcm_key_manager_test'
add_executable(tink_aead_aes_gcm_key_manager_test aes_gcm_key_manager_test.cc)
add_dependencies(
  tink_aead_aes_gcm_key_manager_test
  tink_aead_aes_gcm_key_manager
  tink_aead
  tink_util_status
  tink_util_statusor
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
add_dependencies(tink_aead_aes_gcm_key_manager_test build_external_projects)
target_link_libraries(
  tink_aead_aes_gcm_key_manager_test
  tink_aead_aes_gcm_key_manager
  tink_aead
  tink_util_status
  tink_util_statusor
  tink_proto_aes_eax_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_aead_aes_ctr_hmac_aead_key_manager_test'
add_executable(tink_aead_aes_ctr_hmac_aead_key_manager_test aes_ctr_hmac_aead_key_manager_test.cc)
add_dependencies(
  tink_aead_aes_ctr_hmac_aead_key_manager_test
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_config
  tink_mac_mac_config
  tink_util_status
  tink_util_statusor
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
add_dependencies(tink_aead_aes_ctr_hmac_aead_key_manager_test build_external_projects)
target_link_libraries(
  tink_aead_aes_ctr_hmac_aead_key_manager_test
  tink_aead_aes_ctr_hmac_aead_key_manager
  tink_config
  tink_mac_mac_config
  tink_util_status
  tink_util_statusor
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  gtest gtest_main
)

