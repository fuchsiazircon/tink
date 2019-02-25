# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.


# Proto Library : common_proto
# Proto Library : common_proto
tink_make_protobuf_cpp_lib(
  tink_proto_common_lib
  TINK_PROTO_COMMON_LIB_PROTO_HDRS
  common
)

# CC Proto Library : common_cc_proto
# Proto Library : tink_proto
# Proto Library : tink_proto
tink_make_protobuf_cpp_lib(
  tink_proto_tink_lib
  TINK_PROTO_TINK_LIB_PROTO_HDRS
  tink
)
add_dependencies(tink_proto_tink_lib tink_proto_common_lib)
target_link_libraries(tink_proto_tink_lib tink_proto_common_lib)

# CC Proto Library : tink_cc_proto
# Proto Library : config_proto
# Proto Library : config_proto
tink_make_protobuf_cpp_lib(
  tink_proto_config_lib
  TINK_PROTO_CONFIG_LIB_PROTO_HDRS
  config
)

# CC Proto Library : config_cc_proto
# Proto Library : ecdsa_proto
# Proto Library : ecdsa_proto
tink_make_protobuf_cpp_lib(
  tink_proto_ecdsa_lib
  TINK_PROTO_ECDSA_LIB_PROTO_HDRS
  ecdsa
)
add_dependencies(tink_proto_ecdsa_lib tink_proto_common_lib)
target_link_libraries(tink_proto_ecdsa_lib tink_proto_common_lib)

# CC Proto Library : ecdsa_cc_proto
# Proto Library : hmac_proto
# Proto Library : hmac_proto
tink_make_protobuf_cpp_lib(
  tink_proto_hmac_lib
  TINK_PROTO_HMAC_LIB_PROTO_HDRS
  hmac
)
add_dependencies(tink_proto_hmac_lib tink_proto_common_lib)
target_link_libraries(tink_proto_hmac_lib tink_proto_common_lib)

# CC Proto Library : hmac_cc_proto
# Proto Library : aes_ctr_proto
# Proto Library : aes_ctr_proto
tink_make_protobuf_cpp_lib(
  tink_proto_aes_ctr_lib
  TINK_PROTO_AES_CTR_LIB_PROTO_HDRS
  aes_ctr
)

# Proto Library : aes_ctr_hmac_aead_proto
# Proto Library : aes_ctr_hmac_aead_proto
tink_make_protobuf_cpp_lib(
  tink_proto_aes_ctr_hmac_aead_lib
  TINK_PROTO_AES_CTR_HMAC_AEAD_LIB_PROTO_HDRS
  aes_ctr_hmac_aead
)
add_dependencies(
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_ctr_lib
  tink_proto_hmac_lib
)
target_link_libraries(
  tink_proto_aes_ctr_hmac_aead_lib
  tink_proto_aes_ctr_lib
  tink_proto_hmac_lib
)

# CC Proto Library : aes_ctr_hmac_aead_cc_proto
# Proto Library : aes_gcm_proto
# Proto Library : aes_gcm_proto
tink_make_protobuf_cpp_lib(
  tink_proto_aes_gcm_lib
  TINK_PROTO_AES_GCM_LIB_PROTO_HDRS
  aes_gcm
)

# CC Proto Library : aes_gcm_cc_proto
# Proto Library : aes_eax_proto
# Proto Library : aes_eax_proto
tink_make_protobuf_cpp_lib(
  tink_proto_aes_eax_lib
  TINK_PROTO_AES_EAX_LIB_PROTO_HDRS
  aes_eax
)

# CC Proto Library : aes_eax_cc_proto
# Proto Library : ecies_aead_hkdf_proto
# Proto Library : ecies_aead_hkdf_proto
tink_make_protobuf_cpp_lib(
  tink_proto_ecies_aead_hkdf_lib
  TINK_PROTO_ECIES_AEAD_HKDF_LIB_PROTO_HDRS
  ecies_aead_hkdf
)
add_dependencies(
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)
target_link_libraries(
  tink_proto_ecies_aead_hkdf_lib
  tink_proto_common_lib
  tink_proto_tink_lib
)

# CC Proto Library : ecies_aead_hkdf_cc_proto
# Proto Library : xchacha20_poly1305_proto
# Proto Library : xchacha20_poly1305_proto
tink_make_protobuf_cpp_lib(
  tink_proto_xchacha20_poly1305_lib
  TINK_PROTO_XCHACHA20_POLY1305_LIB_PROTO_HDRS
  xchacha20_poly1305
)

# CC Proto Library : xchacha20_poly1305_cc_proto
# Proto Library : empty_proto
# Proto Library : empty_proto
tink_make_protobuf_cpp_lib(
  tink_proto_empty_lib
  TINK_PROTO_EMPTY_LIB_PROTO_HDRS
  empty
)

# CC Proto Library : empty_cc_proto
