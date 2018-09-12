# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

add_library(tink_subtle_common_enums
            common_enums.cc)

# tests
add_executable(tink_subtle_enums_test
               common_enums_test.cc)
target_link_libraries(tink_subtle_enums_test
                      tink_subtle_common_enums
                      gtest gtest_main)
add_dependencies(tink_subtle_enums_test build_external_projects)
