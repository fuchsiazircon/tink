# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_daead_aes_siv_key_manager'
add_library(tink_daead_aes_siv_key_manager aes_siv_key_manager.cc aes_siv_key_manager.h)
tink_export_hdrs(aes_siv_key_manager.h)
add_dependencies(
  tink_daead_aes_siv_key_manager
  tink_aead
  tink_key_manager
  tink_key_manager_base
  tink_subtle_aes_siv_boringssl
  tink_subtle_random
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_aes_siv_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_daead_aes_siv_key_manager
  tink_aead
  tink_key_manager
  tink_key_manager_base
  tink_subtle_aes_siv_boringssl
  tink_subtle_random
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_aes_siv_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  absl::base
)

# Library: 'tink_daead_deterministic_aead_wrapper'
add_library(tink_daead_deterministic_aead_wrapper deterministic_aead_wrapper.cc deterministic_aead_wrapper.h)
tink_export_hdrs(deterministic_aead_wrapper.h)
add_dependencies(
  tink_daead_deterministic_aead_wrapper
  tink_crypto_format
  tink_deterministic_aead
  tink_primitive_set
  tink_primitive_wrapper
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_daead_deterministic_aead_wrapper
  tink_crypto_format
  tink_deterministic_aead
  tink_primitive_set
  tink_primitive_wrapper
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
  absl::strings
)

# Library: 'tink_daead_deterministic_aead_catalogue'
add_library(tink_daead_deterministic_aead_catalogue deterministic_aead_catalogue.cc deterministic_aead_catalogue.h)
tink_export_hdrs(deterministic_aead_catalogue.h)
add_dependencies(
  tink_daead_deterministic_aead_catalogue
  tink_daead_aes_siv_key_manager
  tink_catalogue
  tink_deterministic_aead
  tink_key_manager
  tink_util_status
)
target_link_libraries(
  tink_daead_deterministic_aead_catalogue
  tink_daead_aes_siv_key_manager
  tink_catalogue
  tink_deterministic_aead
  tink_key_manager
  tink_util_status
  absl::memory
)

# Library: 'tink_daead_deterministic_aead_config'
add_library(tink_daead_deterministic_aead_config deterministic_aead_config.cc deterministic_aead_config.h)
tink_export_hdrs(deterministic_aead_config.h)
add_dependencies(
  tink_daead_deterministic_aead_config
  tink_daead_deterministic_aead_catalogue
  tink_config
  tink_mac_mac_config
  tink_util_status
  tink_proto_config_lib
)
target_link_libraries(
  tink_daead_deterministic_aead_config
  tink_daead_deterministic_aead_catalogue
  tink_config
  tink_mac_mac_config
  tink_util_status
  tink_proto_config_lib
  absl::memory
)

# Library: 'tink_daead_deterministic_aead_factory'
add_library(tink_daead_deterministic_aead_factory deterministic_aead_factory.cc deterministic_aead_factory.h)
tink_export_hdrs(deterministic_aead_factory.h)
add_dependencies(
  tink_daead_deterministic_aead_factory
  tink_daead_deterministic_aead_wrapper
  tink_deterministic_aead
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_daead_deterministic_aead_factory
  tink_daead_deterministic_aead_wrapper
  tink_deterministic_aead
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_registry
  tink_util_status
  tink_util_statusor
  absl::base:core_headers
)

# Library: 'tink_daead_deterministic_aead_key_templates'
add_library(tink_daead_deterministic_aead_key_templates deterministic_aead_key_templates.cc deterministic_aead_key_templates.h)
tink_export_hdrs(deterministic_aead_key_templates.h)
add_dependencies(
  tink_daead_deterministic_aead_key_templates
  tink_proto_aes_siv_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_daead_deterministic_aead_key_templates
  tink_proto_aes_siv_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)

# Test Binary: 'tink_daead_aes_siv_key_manager_test'
add_executable(tink_daead_aes_siv_key_manager_test aes_siv_key_manager_test.cc)
add_dependencies(
  tink_daead_aes_siv_key_manager_test
  tink_daead_aes_siv_key_manager
  tink_aead
  tink_util_status
  tink_util_statusor
  tink_proto_aes_eax_lib
  tink_proto_aes_siv_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
add_dependencies(tink_daead_aes_siv_key_manager_test build_external_projects)
target_link_libraries(
  tink_daead_aes_siv_key_manager_test
  tink_daead_aes_siv_key_manager
  tink_aead
  tink_util_status
  tink_util_statusor
  tink_proto_aes_eax_lib
  tink_proto_aes_siv_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_daead_deterministic_aead_wrapper_test'
add_executable(tink_daead_deterministic_aead_wrapper_test deterministic_aead_wrapper_test.cc)
add_dependencies(
  tink_daead_deterministic_aead_wrapper_test
  tink_daead_deterministic_aead_wrapper
  tink_deterministic_aead
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
)
add_dependencies(tink_daead_deterministic_aead_wrapper_test build_external_projects)
target_link_libraries(
  tink_daead_deterministic_aead_wrapper_test
  tink_daead_deterministic_aead_wrapper
  tink_deterministic_aead
  tink_primitive_set
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
  absl::memory
  gtest gtest_main
)

# Test Binary: 'tink_daead_deterministic_aead_catalogue_test'
add_executable(tink_daead_deterministic_aead_catalogue_test deterministic_aead_catalogue_test.cc)
add_dependencies(
  tink_daead_deterministic_aead_catalogue_test
  tink_daead_deterministic_aead_catalogue
  tink_daead_deterministic_aead_config
  tink_catalogue
  tink_deterministic_aead
  tink_util_status
  tink_util_statusor
)
add_dependencies(tink_daead_deterministic_aead_catalogue_test build_external_projects)
target_link_libraries(
  tink_daead_deterministic_aead_catalogue_test
  tink_daead_deterministic_aead_catalogue
  tink_daead_deterministic_aead_config
  tink_catalogue
  tink_deterministic_aead
  tink_util_status
  tink_util_statusor
  gtest gtest_main
)

# Test Binary: 'tink_daead_deterministic_aead_config_test'
add_executable(tink_daead_deterministic_aead_config_test deterministic_aead_config_test.cc)
add_dependencies(
  tink_daead_deterministic_aead_config_test
  tink_daead_deterministic_aead_config
  tink_daead_deterministic_aead_key_templates
  tink_catalogue
  tink_config
  tink_deterministic_aead
  tink_keyset_handle
  tink_registry
  tink_util_status
  tink_util_test_matchers
  tink_util_test_util
)
add_dependencies(tink_daead_deterministic_aead_config_test build_external_projects)
target_link_libraries(
  tink_daead_deterministic_aead_config_test
  tink_daead_deterministic_aead_config
  tink_daead_deterministic_aead_key_templates
  tink_catalogue
  tink_config
  tink_deterministic_aead
  tink_keyset_handle
  tink_registry
  tink_util_status
  tink_util_test_matchers
  tink_util_test_util
  absl::memory
  gtest gtest_main
)

# Test Binary: 'tink_daead_deterministic_aead_factory_test'
add_executable(tink_daead_deterministic_aead_factory_test deterministic_aead_factory_test.cc)
add_dependencies(
  tink_daead_deterministic_aead_factory_test
  tink_daead_aes_siv_key_manager
  tink_daead_deterministic_aead_config
  tink_daead_deterministic_aead_factory
  tink_crypto_format
  tink_deterministic_aead
  tink_keyset_handle
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_aes_siv_lib
  tink_proto_tink_lib
)
add_dependencies(tink_daead_deterministic_aead_factory_test build_external_projects)
target_link_libraries(
  tink_daead_deterministic_aead_factory_test
  tink_daead_aes_siv_key_manager
  tink_daead_deterministic_aead_config
  tink_daead_deterministic_aead_factory
  tink_crypto_format
  tink_deterministic_aead
  tink_keyset_handle
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_aes_siv_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_daead_deterministic_aead_key_templates_test'
add_executable(tink_daead_deterministic_aead_key_templates_test deterministic_aead_key_templates_test.cc)
add_dependencies(
  tink_daead_deterministic_aead_key_templates_test
  tink_daead_aes_siv_key_manager
  tink_daead_deterministic_aead_key_templates
  tink_proto_aes_siv_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
add_dependencies(tink_daead_deterministic_aead_key_templates_test build_external_projects)
target_link_libraries(
  tink_daead_deterministic_aead_key_templates_test
  tink_daead_aes_siv_key_manager
  tink_daead_deterministic_aead_key_templates
  tink_proto_aes_siv_lib
  tink_proto_common_lib
  tink_proto_tink_lib
  gtest gtest_main
)

