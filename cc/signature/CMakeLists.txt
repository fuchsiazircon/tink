# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_signature_public_key_verify_wrapper'
add_library(tink_signature_public_key_verify_wrapper public_key_verify_wrapper.cc public_key_verify_wrapper.h)
tink_export_hdrs(public_key_verify_wrapper.h)
add_dependencies(
  tink_signature_public_key_verify_wrapper
  tink_crypto_format
  tink_primitive_set
  tink_primitive_wrapper
  tink_public_key_verify
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_public_key_verify_wrapper
  tink_crypto_format
  tink_primitive_set
  tink_primitive_wrapper
  tink_public_key_verify
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
  absl::strings
)

# Library: 'tink_signature_public_key_verify_factory'
add_library(tink_signature_public_key_verify_factory public_key_verify_factory.cc public_key_verify_factory.h)
tink_export_hdrs(public_key_verify_factory.h)
add_dependencies(
  tink_signature_public_key_verify_factory
  tink_signature_public_key_verify_wrapper
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_signature_public_key_verify_factory
  tink_signature_public_key_verify_wrapper
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_statusor
  absl::base:core_headers
)

# Library: 'tink_signature_public_key_sign_wrapper'
add_library(tink_signature_public_key_sign_wrapper public_key_sign_wrapper.cc public_key_sign_wrapper.h)
tink_export_hdrs(public_key_sign_wrapper.h)
add_dependencies(
  tink_signature_public_key_sign_wrapper
  tink_crypto_format
  tink_primitive_set
  tink_primitive_wrapper
  tink_public_key_sign
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_public_key_sign_wrapper
  tink_crypto_format
  tink_primitive_set
  tink_primitive_wrapper
  tink_public_key_sign
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
  absl::strings
)

# Library: 'tink_signature_public_key_sign_factory'
add_library(tink_signature_public_key_sign_factory public_key_sign_factory.cc public_key_sign_factory.h)
tink_export_hdrs(public_key_sign_factory.h)
add_dependencies(
  tink_signature_public_key_sign_factory
  tink_signature_public_key_sign_wrapper
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_public_key_sign
  tink_registry
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_signature_public_key_sign_factory
  tink_signature_public_key_sign_wrapper
  tink_key_manager
  tink_keyset_handle
  tink_primitive_set
  tink_public_key_sign
  tink_registry
  tink_util_status
  tink_util_statusor
  absl::base:core_headers
)

# Library: 'tink_signature_signature_key_templates'
add_library(tink_signature_signature_key_templates signature_key_templates.cc signature_key_templates.h)
tink_export_hdrs(signature_key_templates.h)
add_dependencies(
  tink_signature_signature_key_templates
  tink_subtle_subtle_util_boringssl
  tink_util_constants
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_ed25519_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_signature_key_templates
  tink_subtle_subtle_util_boringssl
  tink_util_constants
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_ed25519_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
  crypto
  absl::memory
  absl::strings
)

# Library: 'tink_signature_ecdsa_sign_key_manager'
add_library(tink_signature_ecdsa_sign_key_manager ecdsa_sign_key_manager.cc ecdsa_sign_key_manager.h)
tink_export_hdrs(ecdsa_sign_key_manager.h)
add_dependencies(
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ecdsa_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_sign
  tink_registry
  tink_subtle_ecdsa_sign_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ecdsa_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_sign
  tink_registry
  tink_subtle_ecdsa_sign_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
  absl::memory
  absl::strings
)

# Library: 'tink_signature_ecdsa_verify_key_manager'
add_library(tink_signature_ecdsa_verify_key_manager ecdsa_verify_key_manager.cc ecdsa_verify_key_manager.h)
tink_export_hdrs(ecdsa_verify_key_manager.h)
add_dependencies(
  tink_signature_ecdsa_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_verify
  tink_registry
  tink_subtle_ecdsa_verify_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_ecdsa_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_verify
  tink_registry
  tink_subtle_ecdsa_verify_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
)

# Library: 'tink_signature_ed25519_sign_key_manager'
add_library(tink_signature_ed25519_sign_key_manager ed25519_sign_key_manager.cc ed25519_sign_key_manager.h)
tink_export_hdrs(ed25519_sign_key_manager.h)
add_dependencies(
  tink_signature_ed25519_sign_key_manager
  tink_signature_ed25519_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_sign
  tink_subtle_ed25519_sign_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_ed25519_lib
  tink_proto_empty_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_ed25519_sign_key_manager
  tink_signature_ed25519_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_sign
  tink_subtle_ed25519_sign_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_ed25519_lib
  tink_proto_empty_lib
  tink_proto_tink_lib
  absl::memory
  absl::strings
)

# Library: 'tink_signature_ed25519_verify_key_manager'
add_library(tink_signature_ed25519_verify_key_manager ed25519_verify_key_manager.cc ed25519_verify_key_manager.h)
tink_export_hdrs(ed25519_verify_key_manager.h)
add_dependencies(
  tink_signature_ed25519_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_verify
  tink_subtle_ed25519_verify_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_ed25519_lib
)
target_link_libraries(
  tink_signature_ed25519_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_verify
  tink_subtle_ed25519_verify_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_validation
  tink_proto_ed25519_lib
  absl::strings
)

# Library: 'tink_signature_sig_util'
add_library(tink_signature_sig_util sig_util.cc sig_util.h)
tink_export_hdrs(sig_util.h)
add_dependencies(
  tink_signature_sig_util
  tink_public_key_sign
  tink_public_key_verify
  tink_util_status
)
target_link_libraries(
  tink_signature_sig_util
  tink_public_key_sign
  tink_public_key_verify
  tink_util_status
)

# Library: 'tink_signature_rsa_ssa_pkcs1_sign_key_manager'
add_library(tink_signature_rsa_ssa_pkcs1_sign_key_manager rsa_ssa_pkcs1_sign_key_manager.cc rsa_ssa_pkcs1_sign_key_manager.h)
tink_export_hdrs(rsa_ssa_pkcs1_sign_key_manager.h)
add_dependencies(
  tink_signature_rsa_ssa_pkcs1_sign_key_manager
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_signature_sig_util
  tink_key_manager
  tink_key_manager_base
  tink_public_key_sign
  tink_registry
  tink_subtle_rsa_ssa_pkcs1_sign_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_rsa_ssa_pkcs1_sign_key_manager
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_signature_sig_util
  tink_key_manager
  tink_key_manager_base
  tink_public_key_sign
  tink_registry
  tink_subtle_rsa_ssa_pkcs1_sign_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_tink_lib
  absl::memory
  absl::strings
)

# Library: 'tink_signature_rsa_ssa_pkcs1_verify_key_manager'
add_library(tink_signature_rsa_ssa_pkcs1_verify_key_manager rsa_ssa_pkcs1_verify_key_manager.cc rsa_ssa_pkcs1_verify_key_manager.h)
tink_export_hdrs(rsa_ssa_pkcs1_verify_key_manager.h)
add_dependencies(
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_verify
  tink_registry
  tink_subtle_rsa_ssa_pkcs1_verify_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_verify
  tink_registry
  tink_subtle_rsa_ssa_pkcs1_verify_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_tink_lib
)

# Library: 'tink_signature_rsa_ssa_pss_sign_key_manager'
add_library(tink_signature_rsa_ssa_pss_sign_key_manager rsa_ssa_pss_sign_key_manager.cc rsa_ssa_pss_sign_key_manager.h)
tink_export_hdrs(rsa_ssa_pss_sign_key_manager.h)
add_dependencies(
  tink_signature_rsa_ssa_pss_sign_key_manager
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_signature_sig_util
  tink_key_manager
  tink_key_manager_base
  tink_public_key_sign
  tink_registry
  tink_subtle_rsa_ssa_pss_sign_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_rsa_ssa_pss_sign_key_manager
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_signature_sig_util
  tink_key_manager
  tink_key_manager_base
  tink_public_key_sign
  tink_registry
  tink_subtle_rsa_ssa_pss_sign_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
  absl::memory
  absl::strings
)

# Library: 'tink_signature_rsa_ssa_pss_verify_key_manager'
add_library(tink_signature_rsa_ssa_pss_verify_key_manager rsa_ssa_pss_verify_key_manager.cc rsa_ssa_pss_verify_key_manager.h)
tink_export_hdrs(rsa_ssa_pss_verify_key_manager.h)
add_dependencies(
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_verify
  tink_registry
  tink_subtle_rsa_ssa_pss_verify_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_key_manager
  tink_key_manager_base
  tink_public_key_verify
  tink_registry
  tink_subtle_rsa_ssa_pss_verify_boringssl
  tink_subtle_subtle_util_boringssl
  tink_util_enums
  tink_util_errors
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_proto_common_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
)

# Library: 'tink_signature_public_key_sign_catalogue'
add_library(tink_signature_public_key_sign_catalogue public_key_sign_catalogue.cc public_key_sign_catalogue.h)
tink_export_hdrs(public_key_sign_catalogue.h)
add_dependencies(
  tink_signature_public_key_sign_catalogue
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ed25519_sign_key_manager
  tink_signature_rsa_ssa_pkcs1_sign_key_manager
  tink_signature_rsa_ssa_pss_sign_key_manager
  tink_catalogue
  tink_key_manager
  tink_public_key_sign
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_signature_public_key_sign_catalogue
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ed25519_sign_key_manager
  tink_signature_rsa_ssa_pkcs1_sign_key_manager
  tink_signature_rsa_ssa_pss_sign_key_manager
  tink_catalogue
  tink_key_manager
  tink_public_key_sign
  tink_util_status
  tink_util_statusor
)

# Library: 'tink_signature_public_key_verify_catalogue'
add_library(tink_signature_public_key_verify_catalogue public_key_verify_catalogue.cc public_key_verify_catalogue.h)
tink_export_hdrs(public_key_verify_catalogue.h)
add_dependencies(
  tink_signature_public_key_verify_catalogue
  tink_signature_ecdsa_verify_key_manager
  tink_signature_ed25519_verify_key_manager
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_catalogue
  tink_key_manager
  tink_public_key_verify
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_signature_public_key_verify_catalogue
  tink_signature_ecdsa_verify_key_manager
  tink_signature_ed25519_verify_key_manager
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_catalogue
  tink_key_manager
  tink_public_key_verify
  tink_util_status
  tink_util_statusor
)

# Library: 'tink_signature_signature_config'
add_library(tink_signature_signature_config signature_config.cc signature_config.h)
tink_export_hdrs(signature_config.h)
add_dependencies(
  tink_signature_signature_config
  tink_signature_public_key_sign_catalogue
  tink_signature_public_key_verify_catalogue
  tink_config
  tink_registry
  tink_util_status
  tink_proto_config_lib
)
target_link_libraries(
  tink_signature_signature_config
  tink_signature_public_key_sign_catalogue
  tink_signature_public_key_verify_catalogue
  tink_config
  tink_registry
  tink_util_status
  tink_proto_config_lib
  absl::memory
)

# Test Binary: 'tink_signature_public_key_verify_wrapper_test'
add_executable(tink_signature_public_key_verify_wrapper_test public_key_verify_wrapper_test.cc)
add_dependencies(
  tink_signature_public_key_verify_wrapper_test
  tink_signature_public_key_verify_wrapper
  tink_primitive_set
  tink_public_key_sign
  tink_public_key_verify
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
)
add_dependencies(tink_signature_public_key_verify_wrapper_test build_external_projects)
target_link_libraries(
  tink_signature_public_key_verify_wrapper_test
  tink_signature_public_key_verify_wrapper
  tink_primitive_set
  tink_public_key_sign
  tink_public_key_verify
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_signature_public_key_verify_factory_test'
add_executable(tink_signature_public_key_verify_factory_test public_key_verify_factory_test.cc)
add_dependencies(
  tink_signature_public_key_verify_factory_test
  tink_signature_ecdsa_verify_key_manager
  tink_signature_public_key_verify_factory
  tink_signature_signature_config
  tink_config
  tink_keyset_handle
  tink_public_key_verify
  tink_registry
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_public_key_verify_factory_test build_external_projects)
target_link_libraries(
  tink_signature_public_key_verify_factory_test
  tink_signature_ecdsa_verify_key_manager
  tink_signature_public_key_verify_factory
  tink_signature_signature_config
  tink_config
  tink_keyset_handle
  tink_public_key_verify
  tink_registry
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_signature_public_key_sign_wrapper_test'
add_executable(tink_signature_public_key_sign_wrapper_test public_key_sign_wrapper_test.cc)
add_dependencies(
  tink_signature_public_key_sign_wrapper_test
  tink_signature_public_key_sign_wrapper
  tink_crypto_format
  tink_primitive_set
  tink_public_key_sign
  tink_public_key_verify
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
)
add_dependencies(tink_signature_public_key_sign_wrapper_test build_external_projects)
target_link_libraries(
  tink_signature_public_key_sign_wrapper_test
  tink_signature_public_key_sign_wrapper
  tink_crypto_format
  tink_primitive_set
  tink_public_key_sign
  tink_public_key_verify
  tink_util_status
  tink_util_test_util
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_signature_public_key_sign_factory_test'
add_executable(tink_signature_public_key_sign_factory_test public_key_sign_factory_test.cc)
add_dependencies(
  tink_signature_public_key_sign_factory_test
  tink_signature_ecdsa_sign_key_manager
  tink_signature_public_key_sign_factory
  tink_signature_signature_config
  tink_config
  tink_keyset_handle
  tink_public_key_sign
  tink_registry
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_public_key_sign_factory_test build_external_projects)
target_link_libraries(
  tink_signature_public_key_sign_factory_test
  tink_signature_ecdsa_sign_key_manager
  tink_signature_public_key_sign_factory
  tink_signature_signature_config
  tink_config
  tink_keyset_handle
  tink_public_key_sign
  tink_registry
  tink_util_keyset_util
  tink_util_status
  tink_util_test_util
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_signature_ecdsa_verify_key_manager_test'
add_executable(tink_signature_ecdsa_verify_key_manager_test ecdsa_verify_key_manager_test.cc)
add_dependencies(
  tink_signature_ecdsa_verify_key_manager_test
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ecdsa_verify_key_manager
  tink_config
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_ecdsa_verify_key_manager_test build_external_projects)
target_link_libraries(
  tink_signature_ecdsa_verify_key_manager_test
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ecdsa_verify_key_manager
  tink_config
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_signature_ed25519_verify_key_manager_test'
add_executable(tink_signature_ed25519_verify_key_manager_test ed25519_verify_key_manager_test.cc)
add_dependencies(
  tink_signature_ed25519_verify_key_manager_test
  tink_signature_ed25519_sign_key_manager
  tink_signature_ed25519_verify_key_manager
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ed25519_lib
  tink_proto_empty_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_ed25519_verify_key_manager_test build_external_projects)
target_link_libraries(
  tink_signature_ed25519_verify_key_manager_test
  tink_signature_ed25519_sign_key_manager
  tink_signature_ed25519_verify_key_manager
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ed25519_lib
  tink_proto_empty_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_signature_rsa_ssa_pkcs1_verify_key_manager_test'
add_executable(tink_signature_rsa_ssa_pkcs1_verify_key_manager_test rsa_ssa_pkcs1_verify_key_manager_test.cc)
add_dependencies(
  tink_signature_rsa_ssa_pkcs1_verify_key_manager_test
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_config
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_rsa_ssa_pkcs1_verify_key_manager_test build_external_projects)
target_link_libraries(
  tink_signature_rsa_ssa_pkcs1_verify_key_manager_test
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_config
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_tink_lib
  absl::strings
  gtest gtest_main
)

# Test Binary: 'tink_signature_rsa_ssa_pss_verify_key_manager_test'
add_executable(tink_signature_rsa_ssa_pss_verify_key_manager_test rsa_ssa_pss_verify_key_manager_test.cc)
add_dependencies(
  tink_signature_rsa_ssa_pss_verify_key_manager_test
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_config
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_rsa_ssa_pss_verify_key_manager_test build_external_projects)
target_link_libraries(
  tink_signature_rsa_ssa_pss_verify_key_manager_test
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_config
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
  absl::strings
  gtest gtest_main
)

# Test Binary: 'tink_signature_ecdsa_sign_key_manager_test'
add_executable(tink_signature_ecdsa_sign_key_manager_test ecdsa_sign_key_manager_test.cc)
add_dependencies(
  tink_signature_ecdsa_sign_key_manager_test
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ecdsa_verify_key_manager
  tink_signature_signature_key_templates
  tink_config
  tink_public_key_sign
  tink_registry
  tink_aead_aead_key_templates
  tink_aead_aes_gcm_key_manager
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_ecdsa_sign_key_manager_test build_external_projects)
target_link_libraries(
  tink_signature_ecdsa_sign_key_manager_test
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ecdsa_verify_key_manager
  tink_signature_signature_key_templates
  tink_config
  tink_public_key_sign
  tink_registry
  tink_aead_aead_key_templates
  tink_aead_aes_gcm_key_manager
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_signature_ed25519_sign_key_manager_test'
add_executable(tink_signature_ed25519_sign_key_manager_test ed25519_sign_key_manager_test.cc)
add_dependencies(
  tink_signature_ed25519_sign_key_manager_test
  tink_signature_ed25519_sign_key_manager
  tink_signature_ed25519_verify_key_manager
  tink_signature_signature_key_templates
  tink_public_key_sign
  tink_registry
  tink_aead_aead_key_templates
  tink_aead_aes_gcm_key_manager
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ed25519_lib
  tink_proto_empty_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_ed25519_sign_key_manager_test build_external_projects)
target_link_libraries(
  tink_signature_ed25519_sign_key_manager_test
  tink_signature_ed25519_sign_key_manager
  tink_signature_ed25519_verify_key_manager
  tink_signature_signature_key_templates
  tink_public_key_sign
  tink_registry
  tink_aead_aead_key_templates
  tink_aead_aes_gcm_key_manager
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_ed25519_lib
  tink_proto_empty_lib
  tink_proto_tink_lib
  gtest gtest_main
)

# Test Binary: 'tink_signature_rsa_ssa_pkcs1_sign_key_manager_test'
add_executable(tink_signature_rsa_ssa_pkcs1_sign_key_manager_test rsa_ssa_pkcs1_sign_key_manager_test.cc)
add_dependencies(
  tink_signature_rsa_ssa_pkcs1_sign_key_manager_test
  tink_signature_rsa_ssa_pkcs1_sign_key_manager
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_signature_signature_key_templates
  tink_config
  tink_public_key_sign
  tink_registry
  tink_aead_aead_key_templates
  tink_aead_aes_gcm_key_manager
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_rsa_ssa_pkcs1_sign_key_manager_test build_external_projects)
target_link_libraries(
  tink_signature_rsa_ssa_pkcs1_sign_key_manager_test
  tink_signature_rsa_ssa_pkcs1_sign_key_manager
  tink_signature_rsa_ssa_pkcs1_verify_key_manager
  tink_signature_signature_key_templates
  tink_config
  tink_public_key_sign
  tink_registry
  tink_aead_aead_key_templates
  tink_aead_aes_gcm_key_manager
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_tink_lib
  crypto
  gtest gtest_main
)

# Test Binary: 'tink_signature_rsa_ssa_pss_sign_key_manager_test'
add_executable(tink_signature_rsa_ssa_pss_sign_key_manager_test rsa_ssa_pss_sign_key_manager_test.cc)
add_dependencies(
  tink_signature_rsa_ssa_pss_sign_key_manager_test
  tink_signature_rsa_ssa_pss_sign_key_manager
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_signature_signature_key_templates
  tink_config
  tink_public_key_sign
  tink_registry
  tink_aead_aead_key_templates
  tink_aead_aes_gcm_key_manager
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_rsa_ssa_pss_sign_key_manager_test build_external_projects)
target_link_libraries(
  tink_signature_rsa_ssa_pss_sign_key_manager_test
  tink_signature_rsa_ssa_pss_sign_key_manager
  tink_signature_rsa_ssa_pss_verify_key_manager
  tink_signature_signature_key_templates
  tink_config
  tink_public_key_sign
  tink_registry
  tink_aead_aead_key_templates
  tink_aead_aes_gcm_key_manager
  tink_subtle_subtle_util_boringssl
  tink_util_status
  tink_util_test_util
  tink_proto_aes_eax_lib
  tink_proto_common_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
  crypto
  gtest gtest_main
)

# Test Binary: 'tink_signature_public_key_sign_catalogue_test'
add_executable(tink_signature_public_key_sign_catalogue_test public_key_sign_catalogue_test.cc)
add_dependencies(
  tink_signature_public_key_sign_catalogue_test
  tink_signature_public_key_sign_catalogue
  tink_catalogue
  tink_util_status
  tink_util_statusor
)
add_dependencies(tink_signature_public_key_sign_catalogue_test build_external_projects)
target_link_libraries(
  tink_signature_public_key_sign_catalogue_test
  tink_signature_public_key_sign_catalogue
  tink_catalogue
  tink_util_status
  tink_util_statusor
  gtest gtest_main
)

# Test Binary: 'tink_signature_public_key_verify_catalogue_test'
add_executable(tink_signature_public_key_verify_catalogue_test public_key_verify_catalogue_test.cc)
add_dependencies(
  tink_signature_public_key_verify_catalogue_test
  tink_signature_public_key_verify_catalogue
  tink_catalogue
  tink_util_status
  tink_util_statusor
)
add_dependencies(tink_signature_public_key_verify_catalogue_test build_external_projects)
target_link_libraries(
  tink_signature_public_key_verify_catalogue_test
  tink_signature_public_key_verify_catalogue
  tink_catalogue
  tink_util_status
  tink_util_statusor
  gtest gtest_main
)

# Test Binary: 'tink_signature_signature_config_test'
add_executable(tink_signature_signature_config_test signature_config_test.cc)
add_dependencies(
  tink_signature_signature_config_test
  tink_signature_signature_config
  tink_signature_signature_key_templates
  tink_catalogue
  tink_config
  tink_keyset_handle
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_test_matchers
  tink_util_test_util
)
add_dependencies(tink_signature_signature_config_test build_external_projects)
target_link_libraries(
  tink_signature_signature_config_test
  tink_signature_signature_config
  tink_signature_signature_key_templates
  tink_catalogue
  tink_config
  tink_keyset_handle
  tink_public_key_sign
  tink_public_key_verify
  tink_registry
  tink_util_status
  tink_util_test_matchers
  tink_util_test_util
  absl::memory
  gtest gtest_main
)

# Test Binary: 'tink_signature_signature_key_templates_test'
add_executable(tink_signature_signature_key_templates_test signature_key_templates_test.cc)
add_dependencies(
  tink_signature_signature_key_templates_test
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ed25519_sign_key_manager
  tink_signature_rsa_ssa_pkcs1_sign_key_manager
  tink_signature_rsa_ssa_pss_sign_key_manager
  tink_signature_signature_key_templates
  tink_subtle_subtle_util_boringssl
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_ed25519_lib
  tink_proto_empty_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
)
add_dependencies(tink_signature_signature_key_templates_test build_external_projects)
target_link_libraries(
  tink_signature_signature_key_templates_test
  tink_signature_ecdsa_sign_key_manager
  tink_signature_ed25519_sign_key_manager
  tink_signature_rsa_ssa_pkcs1_sign_key_manager
  tink_signature_rsa_ssa_pss_sign_key_manager
  tink_signature_signature_key_templates
  tink_subtle_subtle_util_boringssl
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_ed25519_lib
  tink_proto_empty_lib
  tink_proto_rsa_ssa_pkcs1_lib
  tink_proto_rsa_ssa_pss_lib
  tink_proto_tink_lib
  crypto
  gtest gtest_main
)

