# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_mac_mac_wrapper'
add_library(tink_mac_mac_wrapper mac_wrapper.cc mac_wrapper.h)
tink_export_hdrs(mac_wrapper.h)
add_dependencies(
  tink_mac_mac_wrapper
  tink_crypto_format
  tink_mac
  tink_primitive_set
  tink_primitive_wrapper
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_mac_mac_wrapper
  tink_crypto_format
  tink_mac
  tink_primitive_set
  tink_primitive_wrapper
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
)

# Library: 'tink_mac_mac_config'
add_library(tink_mac_mac_config mac_config.cc mac_config.h)
tink_export_hdrs(mac_config.h)
add_dependencies(
  tink_mac_mac_config
  tink_mac_mac_catalogue
  tink_config
  tink_util_status
  tink_proto_config_lib
)
target_link_libraries(
  tink_mac_mac_config
  tink_mac_mac_catalogue
  tink_config
  tink_util_status
  tink_proto_config_lib
  absl::memory
)

# Library: 'tink_mac_mac_catalogue'
add_library(tink_mac_mac_catalogue mac_catalogue.cc mac_catalogue.h)
tink_export_hdrs(mac_catalogue.h)
add_dependencies(
  tink_mac_mac_catalogue
  tink_mac_hmac_key_manager
  tink_catalogue
  tink_util_status
)
target_link_libraries(
  tink_mac_mac_catalogue
  tink_mac_hmac_key_manager
  tink_catalogue
  tink_util_status
)

# Library: 'tink_mac_mac_factory'
add_library(tink_mac_mac_factory mac_factory.cc mac_factory.h)
tink_export_hdrs(mac_factory.h)
add_dependencies(
  tink_mac_mac_factory
  tink_mac_mac_wrapper
  tink_key_manager
  tink_keyset_handle
  tink_mac
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_mac_mac_factory
  tink_mac_mac_wrapper
  tink_key_manager
  tink_keyset_handle
  tink_mac
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
  absl::base:core_headers
)

# Library: 'tink_mac_mac_key_templates'
add_library(tink_mac_mac_key_templates mac_key_templates.cc mac_key_templates.h)
tink_export_hdrs(mac_key_templates.h)
add_dependencies(
  tink_mac_mac_key_templates
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_mac_mac_key_templates
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
)

# Library: 'tink_mac_hmac_key_manager'
add_library(tink_mac_hmac_key_manager hmac_key_manager.cc hmac_key_manager.h)
tink_export_hdrs(hmac_key_manager.h)
add_dependencies(
  tink_mac_hmac_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_mac
  tink_subtle_hmac_boringssl
  tink_subtle_random
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_mac_hmac_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_mac
  tink_subtle_hmac_boringssl
  tink_subtle_random
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
)

# Test Binary: 'tink_mac_mac_wrapper_test'
add_executable(tink_mac_mac_wrapper_test mac_wrapper_test.cc)
add_dependencies(
  tink_mac_mac_wrapper_test
  tink_mac_mac_wrapper
  tink_crypto_format
  tink_mac
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
)
add_dependencies(tink_mac_mac_wrapper_test build_external_projects)
target_link_libraries(
  tink_mac_mac_wrapper_test
  tink_mac_mac_wrapper
  tink_crypto_format
  tink_mac
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_mac_mac_catalogue_test'
add_executable(tink_mac_mac_catalogue_test mac_catalogue_test.cc)
add_dependencies(
  tink_mac_mac_catalogue_test
  tink_mac_mac_catalogue
  tink_mac_mac_config
  tink_catalogue
  tink_config
  tink_util_status
  tink_util_statusor
)
add_dependencies(tink_mac_mac_catalogue_test build_external_projects)
target_link_libraries(
  tink_mac_mac_catalogue_test
  tink_mac_mac_catalogue
  tink_mac_mac_config
  tink_catalogue
  tink_config
  tink_util_status
  tink_util_statusor
  gtest gtest_main
)

# Test Binary: 'tink_mac_mac_config_test'
add_executable(tink_mac_mac_config_test mac_config_test.cc)
add_dependencies(
  tink_mac_mac_config_test
  tink_mac_mac_config
  tink_mac_mac_key_templates
  tink_catalogue
  tink_config
  tink_keyset_handle
  tink_mac
  tink_registry
  tink_util_status
  tink_util_test_matchers
  tink_util_test_util
)
add_dependencies(tink_mac_mac_config_test build_external_projects)
target_link_libraries(
  tink_mac_mac_config_test
  tink_mac_mac_config
  tink_mac_mac_key_templates
  tink_catalogue
  tink_config
  tink_keyset_handle
  tink_mac
  tink_registry
  tink_util_status
  tink_util_test_matchers
  tink_util_test_util
  gtest gtest_main
)

# Test Binary: 'tink_mac_mac_factory_test'
add_executable(tink_mac_mac_factory_test mac_factory_test.cc)
add_dependencies(
  tink_mac_mac_factory_test
  tink_mac_mac_config
  tink_mac_mac_factory
  tink_mac_mac_wrapper
  tink_config
  tink_crypto_format
  tink_keyset_handle
  tink_mac
  tink_mac_hmac_key_manager
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
)
add_dependencies(tink_mac_mac_factory_test build_external_projects)
target_link_libraries(
  tink_mac_mac_factory_test
  tink_mac_mac_config
  tink_mac_mac_factory
  tink_mac_mac_wrapper
  tink_config
  tink_crypto_format
  tink_keyset_handle
  tink_mac
  tink_mac_hmac_key_manager
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_mac_mac_key_templates_test'
add_executable(tink_mac_mac_key_templates_test mac_key_templates_test.cc)
add_dependencies(
  tink_mac_mac_key_templates_test
  tink_mac_hmac_key_manager
  tink_mac_mac_key_templates
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
)
add_dependencies(tink_mac_mac_key_templates_test build_external_projects)
target_link_libraries(
  tink_mac_mac_key_templates_test
  tink_mac_hmac_key_manager
  tink_mac_mac_key_templates
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_mac_hmac_key_manager_test'
add_executable(tink_mac_hmac_key_manager_test hmac_key_manager_test.cc)
add_dependencies(
  tink_mac_hmac_key_manager_test
  tink_mac_hmac_key_manager
  tink_mac
  tink_util_status
  tink_util_statusor
  tink_proto_aes_ctr_lib
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
)
add_dependencies(tink_mac_hmac_key_manager_test build_external_projects)
target_link_libraries(
  tink_mac_hmac_key_manager_test
  tink_mac_hmac_key_manager
  tink_mac
  tink_util_status
  tink_util_statusor
  tink_proto_aes_ctr_lib
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_common_lib
  tink_proto_hmac_lib
  tink_proto_tink_lib
  gtest gtest_main
)

