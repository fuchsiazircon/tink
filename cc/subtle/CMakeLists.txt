# Copyright 2019 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.


# CC Library : ind_cpa_cipher
# CC Library : ind_cpa_cipher
add_library(tink_cc_subtle_ind_cpa_cipher ind_cpa_cipher.h)
set_target_properties(
  tink_cc_subtle_ind_cpa_cipher
  PROPERTIES
  LINKER_LANGUAGE
  CXX
)
tink_export_hdrs(ind_cpa_cipher.h)
add_dependencies(tink_cc_subtle_ind_cpa_cipher tink_cc_util_statusor)
target_link_libraries(
  tink_cc_subtle_ind_cpa_cipher
  tink_cc_util_statusor
  absl::strings
)

# CC Library : ecies_hkdf_recipient_kem_boringssl
# CC Library : ecies_hkdf_recipient_kem_boringssl
add_library(
  tink_cc_subtle_ecies_hkdf_recipient_kem_boringssl
  ecies_hkdf_recipient_kem_boringssl.h
  ecies_hkdf_recipient_kem_boringssl.cc
)
tink_export_hdrs(ecies_hkdf_recipient_kem_boringssl.h)
add_dependencies(
  tink_cc_subtle_ecies_hkdf_recipient_kem_boringssl
  tink_cc_subtle_common_enums
  tink_cc_subtle_hkdf
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_ecies_hkdf_recipient_kem_boringssl
  tink_cc_subtle_common_enums
  tink_cc_subtle_hkdf
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::memory
  absl::strings
)

# CC Library : ecies_hkdf_sender_kem_boringssl
# CC Library : ecies_hkdf_sender_kem_boringssl
add_library(
  tink_cc_subtle_ecies_hkdf_sender_kem_boringssl
  ecies_hkdf_sender_kem_boringssl.h
  ecies_hkdf_sender_kem_boringssl.cc
)
tink_export_hdrs(ecies_hkdf_sender_kem_boringssl.h)
add_dependencies(
  tink_cc_subtle_ecies_hkdf_sender_kem_boringssl
  tink_cc_subtle_common_enums
  tink_cc_subtle_hkdf
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_ecies_hkdf_sender_kem_boringssl
  tink_cc_subtle_common_enums
  tink_cc_subtle_hkdf
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::memory
  absl::strings
)

# CC Library : ec_util
# CC Library : ec_util
add_library(tink_cc_subtle_ec_util ec_util.h ec_util.cc)
tink_export_hdrs(ec_util.h)
add_dependencies(
  tink_cc_subtle_ec_util
  tink_cc_subtle_common_enums
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_ec_util
  tink_cc_subtle_common_enums
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::strings
)

# CC Library : hkdf
# CC Library : hkdf
add_library(tink_cc_subtle_hkdf hkdf.h hkdf.cc)
tink_export_hdrs(hkdf.h)
add_dependencies(
  tink_cc_subtle_hkdf
  tink_cc_subtle_common_enums
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_hkdf
  tink_cc_subtle_common_enums
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::strings
)

# CC Library : hmac_boringssl
# CC Library : hmac_boringssl
add_library(tink_cc_subtle_hmac_boringssl hmac_boringssl.h hmac_boringssl.cc)
tink_export_hdrs(hmac_boringssl.h)
add_dependencies(
  tink_cc_subtle_hmac_boringssl
  tink_cc_subtle_common_enums
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_mac
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_hmac_boringssl
  tink_cc_subtle_common_enums
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_mac
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::strings
)

# CC Library : aes_gcm_boringssl
# CC Library : aes_gcm_boringssl
add_library(
  tink_cc_subtle_aes_gcm_boringssl
  aes_gcm_boringssl.h
  aes_gcm_boringssl.cc
)
tink_export_hdrs(aes_gcm_boringssl.h)
add_dependencies(
  tink_cc_subtle_aes_gcm_boringssl
  tink_cc_subtle_random
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_aead
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_aes_gcm_boringssl
  tink_cc_subtle_random
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_aead
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::strings
)

# CC Library : aes_eax_boringssl
# CC Library : aes_eax_boringssl
add_library(
  tink_cc_subtle_aes_eax_boringssl
  aes_eax_boringssl.h
  aes_eax_boringssl.cc
)
tink_export_hdrs(aes_eax_boringssl.h)
add_dependencies(
  tink_cc_subtle_aes_eax_boringssl
  tink_cc_subtle_random
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_aead
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_aes_eax_boringssl
  tink_cc_subtle_random
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_aead
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::strings
)

# CC Library : encrypt_then_authenticate
# CC Library : encrypt_then_authenticate
add_library(
  tink_cc_subtle_encrypt_then_authenticate
  encrypt_then_authenticate.h
  encrypt_then_authenticate.cc
)
tink_export_hdrs(encrypt_then_authenticate.h)
add_dependencies(
  tink_cc_subtle_encrypt_then_authenticate
  tink_cc_subtle_aes_ctr_boringssl
  tink_cc_subtle_ind_cpa_cipher
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_aead
  tink_cc_mac
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_encrypt_then_authenticate
  tink_cc_subtle_aes_ctr_boringssl
  tink_cc_subtle_ind_cpa_cipher
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_aead
  tink_cc_mac
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  absl::strings
)

# CC Library : aes_ctr_boringssl
# CC Library : aes_ctr_boringssl
add_library(
  tink_cc_subtle_aes_ctr_boringssl
  aes_ctr_boringssl.h
  aes_ctr_boringssl.cc
)
tink_export_hdrs(aes_ctr_boringssl.h)
add_dependencies(
  tink_cc_subtle_aes_ctr_boringssl
  tink_cc_subtle_ind_cpa_cipher
  tink_cc_subtle_random
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_aes_ctr_boringssl
  tink_cc_subtle_ind_cpa_cipher
  tink_cc_subtle_random
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::strings
)

# CC Library : random
# CC Library : random
add_library(tink_cc_subtle_random random.h random.cc)
tink_export_hdrs(random.h)
target_link_libraries(tink_cc_subtle_random crypto)

# CC Library : xchacha20_poly1305_boringssl
# CC Library : xchacha20_poly1305_boringssl
add_library(
  tink_cc_subtle_xchacha20_poly1305_boringssl
  xchacha20_poly1305_boringssl.h
  xchacha20_poly1305_boringssl.cc
)
tink_export_hdrs(xchacha20_poly1305_boringssl.h)
add_dependencies(
  tink_cc_subtle_xchacha20_poly1305_boringssl
  tink_cc_subtle_common_enums
  tink_cc_subtle_random
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_aead
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_xchacha20_poly1305_boringssl
  tink_cc_subtle_common_enums
  tink_cc_subtle_random
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_aead
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::strings
)

# CC Library : common_enums
# CC Library : common_enums
add_library(tink_cc_subtle_common_enums common_enums.h common_enums.cc)
tink_export_hdrs(common_enums.h)

# CC Library : subtle_util_boringssl
# CC Library : subtle_util_boringssl
add_library(
  tink_cc_subtle_subtle_util_boringssl
  subtle_util_boringssl.h
  subtle_util_boringssl.cc
)
tink_export_hdrs(subtle_util_boringssl.h)
add_dependencies(
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_subtle_common_enums
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
)
target_link_libraries(
  tink_cc_subtle_subtle_util_boringssl
  tink_cc_subtle_common_enums
  tink_cc_util_errors
  tink_cc_util_status
  tink_cc_util_statusor
  crypto
  absl::strings
)

