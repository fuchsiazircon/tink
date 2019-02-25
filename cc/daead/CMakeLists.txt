# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.


# CC Library : deterministic_aead_wrapper
# CC Library : deterministic_aead_wrapper
add_library(
  tink_cc_daead_deterministic_aead_wrapper
  deterministic_aead_wrapper.h
  deterministic_aead_wrapper.cc
)
tink_export_hdrs(deterministic_aead_wrapper.h)
add_dependencies(
  tink_cc_daead_deterministic_aead_wrapper
  tink_cc_crypto_format
  tink_cc_deterministic_aead
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_cc_daead_deterministic_aead_wrapper
  tink_cc_crypto_format
  tink_cc_deterministic_aead
  tink_cc_primitive_set
  tink_cc_primitive_wrapper
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  tink_proto_tink_lib
  absl::strings
)

