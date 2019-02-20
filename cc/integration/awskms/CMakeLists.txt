# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_integration_awskms_aws_crypto'
add_library(tink_integration_awskms_aws_crypto aws_crypto.cc aws_crypto.h)
tink_export_hdrs(aws_crypto.h)
target_link_libraries(
  tink_integration_awskms_aws_crypto
  UNKNOWN DEPENDENCY!!!! ==== @aws_cpp_sdk//:aws_sdk_core
  crypto
  absl::base
)

# Library: 'tink_integration_awskms_aws_kms_aead'
add_library(tink_integration_awskms_aws_kms_aead aws_kms_aead.cc aws_kms_aead.h)
tink_export_hdrs(aws_kms_aead.h)
add_dependencies(
  tink_integration_awskms_aws_kms_aead
  tink_aead
  tink_util_errors
  tink_util_status
  tink_util_statusor
)
target_link_libraries(
  tink_integration_awskms_aws_kms_aead
  tink_aead
  tink_util_errors
  tink_util_status
  tink_util_statusor
  UNKNOWN DEPENDENCY!!!! ==== @aws_cpp_sdk//:aws_sdk_core
)

# Test Binary: 'tink_integration_awskms_aws_kms_aead_test'
add_executable(tink_integration_awskms_aws_kms_aead_test aws_kms_aead_test.cc)
add_dependencies(
  tink_integration_awskms_aws_kms_aead_test
  tink_integration_awskms_aws_kms_aead
  tink_util_errors
  tink_util_status
  tink_util_statusor
)
add_dependencies(tink_integration_awskms_aws_kms_aead_test build_external_projects)
target_link_libraries(
  tink_integration_awskms_aws_kms_aead_test
  tink_integration_awskms_aws_kms_aead
  tink_util_errors
  tink_util_status
  tink_util_statusor
  UNKNOWN DEPENDENCY!!!! ==== @aws_cpp_sdk//:aws_sdk_core
  gtest gtest_main
)

