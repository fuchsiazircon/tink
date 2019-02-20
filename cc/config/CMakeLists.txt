# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Library: 'tink_config_tink_config'
add_library(tink_config_tink_config tink_config.cc tink_config.h)
tink_export_hdrs(tink_config.h)
add_dependencies(
  tink_config_tink_config
  tink_config
  tink_key_manager
  tink_daead_deterministic_aead_config
  tink_hybrid_hybrid_config
  tink_signature_signature_config
  tink_util_status
  tink_proto_config_lib
)
target_link_libraries(
  tink_config_tink_config
  tink_config
  tink_key_manager
  tink_daead_deterministic_aead_config
  tink_hybrid_hybrid_config
  tink_signature_signature_config
  tink_util_status
  tink_proto_config_lib
)

