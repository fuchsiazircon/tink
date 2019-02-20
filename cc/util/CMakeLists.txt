# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_util_constants'
add_library(tink_util_constants constants.cc constants.h)
tink_export_hdrs(constants.h)
target_link_libraries(tink_util_constants absl::base:core_headers)

# Library: 'tink_util_errors'
add_library(tink_util_errors errors.cc errors.h)
tink_export_hdrs(errors.h)
add_dependencies(tink_util_errors tink_util_status)
target_link_libraries(tink_util_errors tink_util_status)

# Library: 'tink_util_enums'
add_library(tink_util_enums enums.cc enums.h)
tink_export_hdrs(enums.h)
add_dependencies(
  tink_util_enums
  tink_subtle_common_enums
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_util_enums
  tink_subtle_common_enums
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_tink_lib
  absl::strings
)

# Library: 'tink_util_status'
add_library(tink_util_status status.cc status.h)
tink_export_hdrs(status.h)

# Library: 'tink_util_statusor'
add_library(tink_util_statusor statusor.h statusor.h)
tink_export_hdrs(statusor.h)
add_dependencies(tink_util_statusor tink_util_status)
target_link_libraries(tink_util_statusor tink_util_status)

# Library: 'tink_util_validation'
add_library(tink_util_validation validation.cc validation.h)
tink_export_hdrs(validation.h)
add_dependencies(
  tink_util_validation
  tink_util_errors
  tink_util_status
  tink_proto_tink_lib
)
target_link_libraries(
  tink_util_validation
  tink_util_errors
  tink_util_status
  tink_proto_tink_lib
)

# Library: 'tink_util_file_input_stream'
add_library(tink_util_file_input_stream file_input_stream.cc file_input_stream.h)
tink_export_hdrs(file_input_stream.h)
add_dependencies(
  tink_util_file_input_stream
  tink_util_errors
  tink_util_status
  tink_util_statusor
  tink_input_stream
)
target_link_libraries(
  tink_util_file_input_stream
  tink_util_errors
  tink_util_status
  tink_util_statusor
  tink_input_stream
  absl::memory
)

# Library: 'tink_util_file_output_stream'
add_library(tink_util_file_output_stream file_output_stream.cc file_output_stream.h)
tink_export_hdrs(file_output_stream.h)
add_dependencies(
  tink_util_file_output_stream
  tink_util_errors
  tink_util_status
  tink_util_statusor
  tink_output_stream
)
target_link_libraries(
  tink_util_file_output_stream
  tink_util_errors
  tink_util_status
  tink_util_statusor
  tink_output_stream
  absl::memory
)

# Library: 'tink_util_istream_input_stream'
add_library(tink_util_istream_input_stream istream_input_stream.cc istream_input_stream.h)
tink_export_hdrs(istream_input_stream.h)
add_dependencies(
  tink_util_istream_input_stream
  tink_util_errors
  tink_util_status
  tink_util_statusor
  tink_input_stream
)
target_link_libraries(
  tink_util_istream_input_stream
  tink_util_errors
  tink_util_status
  tink_util_statusor
  tink_input_stream
  absl::memory
)

# Library: 'tink_util_ostream_output_stream'
add_library(tink_util_ostream_output_stream ostream_output_stream.cc ostream_output_stream.h)
tink_export_hdrs(ostream_output_stream.h)
add_dependencies(
  tink_util_ostream_output_stream
  tink_util_errors
  tink_util_status
  tink_util_statusor
  tink_output_stream
)
target_link_libraries(
  tink_util_ostream_output_stream
  tink_util_errors
  tink_util_status
  tink_util_statusor
  tink_output_stream
  absl::memory
)

# Library: 'tink_util_test_util'
add_library(tink_util_test_util test_util.cc test_util.h)
tink_export_hdrs(test_util.h)
add_dependencies(
  tink_util_test_util
  tink_util_enums
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_aead
  tink_cleartext_keyset_handle
  tink_deterministic_aead
  tink_hybrid_decrypt
  tink_hybrid_encrypt
  tink_keyset_handle
  tink_input_stream
  tink_mac
  tink_output_stream
  tink_public_key_sign
  tink_public_key_verify
  tink_streaming_aead
  tink_aead_aes_gcm_key_manager
  tink_subtle_subtle_util_boringssl
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_ed25519_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_util_test_util
  tink_util_enums
  tink_util_protobuf_helper
  tink_util_status
  tink_util_statusor
  tink_aead
  tink_cleartext_keyset_handle
  tink_deterministic_aead
  tink_hybrid_decrypt
  tink_hybrid_encrypt
  tink_keyset_handle
  tink_input_stream
  tink_mac
  tink_output_stream
  tink_public_key_sign
  tink_public_key_verify
  tink_streaming_aead
  tink_aead_aes_gcm_key_manager
  tink_subtle_subtle_util_boringssl
  tink_proto_aes_gcm_lib
  tink_proto_common_lib
  tink_proto_ecdsa_lib
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_ed25519_lib
  tink_proto_tink_lib
  absl::memory
  absl::strings
)

# Library: 'tink_util_test_matchers'
add_library(tink_util_test_matchers test_matchers.h)
set_target_properties(tink_util_test_matchers PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(test_matchers.h)
add_dependencies(tink_util_test_matchers tink_util_status)
add_dependencies(tink_util_test_matchers build_external_projects)
target_link_libraries(tink_util_test_matchers tink_util_status gtest gtest_main)

# Library: 'tink_util_keyset_util'
add_library(tink_util_keyset_util keyset_util.cc keyset_util.h)
tink_export_hdrs(keyset_util.h)
add_dependencies(tink_util_keyset_util tink_keyset_handle tink_proto_tink_lib)
target_link_libraries(
  tink_util_keyset_util
  tink_keyset_handle
  tink_proto_tink_lib
  absl::memory
)

# Library: 'tink_util_protobuf_helper'
add_library(tink_util_protobuf_helper protobuf_helper.h)
set_target_properties(tink_util_protobuf_helper PROPERTIES LINKER_LANGUAGE CXX)
tink_export_hdrs(protobuf_helper.h)
target_link_libraries(tink_util_protobuf_helper protobuf_lite)

# Test Binary: 'tink_util_errors_test'
add_executable(tink_util_errors_test errors_test.cc)
add_dependencies(tink_util_errors_test tink_util_errors tink_util_status)
add_dependencies(tink_util_errors_test build_external_projects)
target_link_libraries(
  tink_util_errors_test
  tink_util_errors
  tink_util_status
  gtest gtest_main
)

# Test Binary: 'tink_util_enums_test'
add_executable(tink_util_enums_test enums_test.cc)
add_dependencies(
  tink_util_enums_test
  tink_util_enums
  tink_subtle_common_enums
  tink_proto_common_lib
)
add_dependencies(tink_util_enums_test build_external_projects)
target_link_libraries(
  tink_util_enums_test
  tink_util_enums
  tink_subtle_common_enums
  tink_proto_common_lib
  gtest gtest_main
)

# Test Binary: 'tink_util_file_input_stream_test'
add_executable(tink_util_file_input_stream_test file_input_stream_test.cc)
add_dependencies(
  tink_util_file_input_stream_test
  tink_util_file_input_stream
  tink_util_test_util
  tink_subtle_random
)
add_dependencies(tink_util_file_input_stream_test build_external_projects)
target_link_libraries(
  tink_util_file_input_stream_test
  tink_util_file_input_stream
  tink_util_test_util
  tink_subtle_random
  absl::memory
  absl::strings
  gtest gtest_main
)

# Test Binary: 'tink_util_file_output_stream_test'
add_executable(tink_util_file_output_stream_test file_output_stream_test.cc)
add_dependencies(
  tink_util_file_output_stream_test
  tink_util_file_output_stream
  tink_util_test_util
  tink_subtle_random
)
add_dependencies(tink_util_file_output_stream_test build_external_projects)
target_link_libraries(
  tink_util_file_output_stream_test
  tink_util_file_output_stream
  tink_util_test_util
  tink_subtle_random
  absl::memory
  absl::strings
  gtest gtest_main
)

# Test Binary: 'tink_util_istream_input_stream_test'
add_executable(tink_util_istream_input_stream_test istream_input_stream_test.cc)
add_dependencies(
  tink_util_istream_input_stream_test
  tink_util_istream_input_stream
  tink_util_test_util
  tink_subtle_random
)
add_dependencies(tink_util_istream_input_stream_test build_external_projects)
target_link_libraries(
  tink_util_istream_input_stream_test
  tink_util_istream_input_stream
  tink_util_test_util
  tink_subtle_random
  absl::memory
  absl::strings
  gtest gtest_main
)

# Test Binary: 'tink_util_ostream_output_stream_test'
add_executable(tink_util_ostream_output_stream_test ostream_output_stream_test.cc)
add_dependencies(
  tink_util_ostream_output_stream_test
  tink_util_ostream_output_stream
  tink_util_test_util
  tink_subtle_random
)
add_dependencies(tink_util_ostream_output_stream_test build_external_projects)
target_link_libraries(
  tink_util_ostream_output_stream_test
  tink_util_ostream_output_stream
  tink_util_test_util
  tink_subtle_random
  absl::memory
  absl::strings
  gtest gtest_main
)

