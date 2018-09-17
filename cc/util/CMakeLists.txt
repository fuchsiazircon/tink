# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

add_library(tink_util_errors
            errors.cc)
target_link_libraries(tink_util_errors
                      tink_util_status)

add_library(tink_util_enums
            enums.cc)
target_link_libraries(tink_util_enums
                      tink_subtle_common_enums
                      tink_proto_common_lib
                      tink_proto_ecdsa_lib
                      tink_proto_tink_lib)

add_library(tink_util_status
            status.cc)

add_library(tink_util_validation
            validation.cc)
target_link_libraries(tink_util_validation
                      tink_util_errors
                      tink_util_status
                      tink_proto_tink_lib)

add_library(tink_util_keyset_util
            keyset_util.cc)
target_link_libraries(tink_util_keyset_util
                      tink_keyset_handle
                      tink_proto_tink_lib)

# tests
add_executable(tink_util_enums_test
               enums_test.cc)
target_link_libraries(tink_util_enums_test
                      tink_util_enums
                      gtest gtest_main)
add_dependencies(tink_util_enums_test build_external_projects)

add_executable(tink_util_errors_test
               errors_test.cc)
target_link_libraries(tink_util_errors_test
                      tink_util_errors
                      gtest gtest_main)
add_dependencies(tink_util_errors_test build_external_projects)
