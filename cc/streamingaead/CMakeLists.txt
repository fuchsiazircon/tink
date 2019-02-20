# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_streamingaead_streaming_aead_wrapper'
add_library(tink_streamingaead_streaming_aead_wrapper streaming_aead_wrapper.cc streaming_aead_wrapper.h)
tink_export_hdrs(streaming_aead_wrapper.h)
add_dependencies(
  tink_streamingaead_streaming_aead_wrapper
  tink_crypto_format
  tink_input_stream
  tink_output_stream
  tink_primitive_set
  tink_primitive_wrapper
  tink_registry
  tink_streaming_aead
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
)
target_link_libraries(
  tink_streamingaead_streaming_aead_wrapper
  tink_crypto_format
  tink_input_stream
  tink_output_stream
  tink_primitive_set
  tink_primitive_wrapper
  tink_registry
  tink_streaming_aead
  tink_util_status
  tink_util_statusor
  tink_proto_tink_lib
  absl::strings
)

