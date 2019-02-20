# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

add_subdirectory(aead)
add_subdirectory(daead)
add_subdirectory(hybrid)
add_subdirectory(mac)
add_subdirectory(signature)
add_subdirectory(subtle)
add_subdirectory(util)

# CC Library : aead
add_library(tink_cc_aead aead.h)
set_target_properties(tink_cc_aead PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(aead.h)
add_dependencies(tink_cc_aead tink_cc_util_statusor)
target_link_libraries(tink_cc_aead tink_cc_util_statusor absl::strings)

# CC Library : deterministic_aead
add_library(tink_cc_deterministic_aead deterministic_aead.h)
set_target_properties(tink_cc_deterministic_aead PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(deterministic_aead.h)
add_dependencies(tink_cc_deterministic_aead tink_cc_util_statusor)
target_link_libraries(
  tink_cc_deterministic_aead
  tink_cc_util_statusor
  absl::strings
)

# CC Library : hybrid_decrypt
add_library(tink_cc_hybrid_decrypt hybrid_decrypt.h)
set_target_properties(tink_cc_hybrid_decrypt PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(hybrid_decrypt.h)
add_dependencies(tink_cc_hybrid_decrypt tink_cc_util_statusor)
target_link_libraries(
  tink_cc_hybrid_decrypt
  tink_cc_util_statusor
  absl::strings
)

# CC Library : hybrid_encrypt
add_library(tink_cc_hybrid_encrypt hybrid_encrypt.h)
set_target_properties(tink_cc_hybrid_encrypt PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(hybrid_encrypt.h)
add_dependencies(tink_cc_hybrid_encrypt tink_cc_util_statusor)
target_link_libraries(
  tink_cc_hybrid_encrypt
  tink_cc_util_statusor
  absl::strings
)

# CC Library : mac
add_library(tink_cc_mac mac.h)
set_target_properties(tink_cc_mac PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(mac.h)
add_dependencies(tink_cc_mac tink_cc_util_status tink_cc_util_statusor)
target_link_libraries(
  tink_cc_mac
  tink_cc_util_status
  tink_cc_util_statusor
  absl::strings
)

# CC Library : public_key_sign
add_library(tink_cc_public_key_sign public_key_sign.h)
set_target_properties(tink_cc_public_key_sign PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(public_key_sign.h)
add_dependencies(tink_cc_public_key_sign tink_cc_util_statusor)
target_link_libraries(
  tink_cc_public_key_sign
  tink_cc_util_statusor
  absl::strings
)

# CC Library : public_key_verify
add_library(tink_cc_public_key_verify public_key_verify.h)
set_target_properties(tink_cc_public_key_verify PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(public_key_verify.h)
add_dependencies(tink_cc_public_key_verify tink_cc_util_status)
target_link_libraries(
  tink_cc_public_key_verify
  tink_cc_util_status
  absl::strings
)

# CC Library : keyset_reader
add_library(tink_cc_keyset_reader keyset_reader.h)
set_target_properties(tink_cc_keyset_reader PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(keyset_reader.h)
add_dependencies(
  tink_cc_keyset_reader
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_keyset_reader
  tink_cc_util_statusor
  tink_proto_tink_lib
)

# CC Library : keyset_writer
add_library(tink_cc_keyset_writer keyset_writer.h)
set_target_properties(tink_cc_keyset_writer PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(keyset_writer.h)
add_dependencies(tink_cc_keyset_writer tink_cc_util_status tink_proto_tink_lib)
target_link_libraries(
  tink_cc_keyset_writer
  tink_cc_util_status
  tink_proto_tink_lib
)

# CC Library : catalogue
add_library(tink_cc_catalogue catalogue.h)
set_target_properties(tink_cc_catalogue PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(catalogue.h)
add_dependencies(tink_cc_catalogue tink_cc_key_manager tink_cc_util_statusor)
target_link_libraries(
  tink_cc_catalogue
  tink_cc_key_manager
  tink_cc_util_statusor
)

# CC Library : config
add_library(tink_cc_config config.h core/config.cc)
tink_export_hdrs(config.h)
add_dependencies(
  tink_cc_config
  tink_cc_aead
  tink_cc_catalogue
  tink_cc_deterministic_aead
  tink_cc_hybrid_decrypt
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_mac
  tink_cc_public_key_sign
  tink_cc_public_key_verify
  tink_cc_registry
  tink_cc_aead_aead_wrapper
  tink_cc_daead_deterministic_aead_wrapper
  tink_cc_hybrid_hybrid_decrypt_wrapper
  tink_cc_hybrid_hybrid_encrypt_wrapper
  tink_cc_mac_mac_wrapper
  tink_cc_signature_public_key_sign_wrapper
  tink_cc_signature_public_key_verify_wrapper
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_config_lib
)
target_link_libraries(
  tink_cc_config
  tink_cc_aead
  tink_cc_catalogue
  tink_cc_deterministic_aead
  tink_cc_hybrid_decrypt
  tink_cc_hybrid_encrypt
  tink_cc_key_manager
  tink_cc_mac
  tink_cc_public_key_sign
  tink_cc_public_key_verify
  tink_cc_registry
  tink_cc_aead_aead_wrapper
  tink_cc_daead_deterministic_aead_wrapper
  tink_cc_hybrid_hybrid_decrypt_wrapper
  tink_cc_hybrid_hybrid_encrypt_wrapper
  tink_cc_mac_mac_wrapper
  tink_cc_signature_public_key_sign_wrapper
  tink_cc_signature_public_key_verify_wrapper
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_config_lib
  absl::strings
)

# CC Library : crypto_format
add_library(tink_cc_crypto_format crypto_format.h core/crypto_format.cc)
tink_export_hdrs(crypto_format.h)
add_dependencies(
  tink_cc_crypto_format
  tink_cc_util_errors
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_crypto_format
  tink_cc_util_errors
  tink_cc_util_statusor
  tink_proto_tink_lib
)

# CC Library : primitive_set
add_library(tink_cc_primitive_set primitive_set.h primitive_set.h)
tink_export_hdrs(primitive_set.h)
add_dependencies(
  tink_cc_primitive_set
  tink_cc_crypto_format
  tink_cc_util_errors
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_primitive_set
  tink_cc_crypto_format
  tink_cc_util_errors
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::memory
  absl::synchronization
)

# CC Library : primitive_wrapper
add_library(tink_cc_primitive_wrapper primitive_wrapper.h)
set_target_properties(tink_cc_primitive_wrapper PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(primitive_wrapper.h)
add_dependencies(
  tink_cc_primitive_wrapper
  tink_cc_primitive_set
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_primitive_wrapper
  tink_cc_primitive_set
  tink_cc_util_statusor
)

# CC Library : registry
add_library(tink_cc_registry registry.h)
set_target_properties(tink_cc_registry PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(registry.h)
add_dependencies(
  tink_cc_registry
  tink_cc_registry_impl
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_registry
  tink_cc_registry_impl
  tink_cc_util_status
  tink_cc_util_statusor
  absl::strings
)

# CC Library : registry_impl
add_library(tink_cc_registry_impl core/registry_impl.h core/registry_impl.cc)
tink_export_hdrs(core/registry_impl.h)
add_dependencies(
  tink_cc_registry_impl
  tink_cc_catalogue
  tink_cc_key_manager
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_registry_impl
  tink_cc_catalogue
  tink_cc_key_manager
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_cc_util_validation
  tink_proto_tink_lib
  absl::base
  absl::strings
  absl::synchronization
)

# CC Library : keyset_handle
add_library(tink_cc_keyset_handle keyset_handle.h core/keyset_handle.cc)
tink_export_hdrs(keyset_handle.h)
add_dependencies(
  tink_cc_keyset_handle
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_keyset_reader
  tink_cc_keyset_writer
  tink_cc_primitive_set
  tink_cc_registry
  tink_cc_util_errors
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_keyset_handle
  tink_cc_aead
  tink_cc_key_manager
  tink_cc_keyset_reader
  tink_cc_keyset_writer
  tink_cc_primitive_set
  tink_cc_registry
  tink_cc_util_errors
  tink_proto_tink_lib
  absl::memory
)

# CC Library : key_manager
add_library(tink_cc_key_manager key_manager.h core/key_manager.cc)
tink_export_hdrs(key_manager.h)
add_dependencies(
  tink_cc_key_manager
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_key_manager
  tink_cc_util_errors
  tink_cc_util_protobuf_helper
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::memory
  absl::strings
)

# CC Library : key_manager_base
add_library(tink_cc_key_manager_base core/key_manager_base.h)
set_target_properties(tink_cc_key_manager_base PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(core/key_manager_base.h)
add_dependencies(
  tink_cc_key_manager_base
  tink_cc_key_manager
  tink_cc_util_constants
  tink_cc_util_errors
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_key_manager_base
  tink_cc_key_manager
  tink_cc_util_constants
  tink_cc_util_errors
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::base
  absl::memory
  absl::strings
)

