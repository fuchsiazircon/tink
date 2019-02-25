# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.


# CC Library : public_key_verify_wrapper
# CC Library : public_key_verify_wrapper
add_library(
  tink_cc_signature_public_key_verify_wrapper
  public_key_verify_wrapper.h
  public_key_verify_wrapper.cc
)
tink_export_hdrs(public_key_verify_wrapper.h)
add_dependencies(
  tink_cc_signature_public_key_verify_wrapper
  tink_cc_crypto_format
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_public_key_verify
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_signature_public_key_verify_wrapper
  tink_cc_crypto_format
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_public_key_verify
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::strings
)

# CC Library : public_key_sign_wrapper
# CC Library : public_key_sign_wrapper
add_library(
  tink_cc_signature_public_key_sign_wrapper
  public_key_sign_wrapper.h
  public_key_sign_wrapper.cc
)
tink_export_hdrs(public_key_sign_wrapper.h)
add_dependencies(
  tink_cc_signature_public_key_sign_wrapper
  tink_cc_crypto_format
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_public_key_sign
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_signature_public_key_sign_wrapper
  tink_cc_crypto_format
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_public_key_sign
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::strings
)

