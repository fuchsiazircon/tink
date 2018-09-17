# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Copy the .h files from subdirectories to the include folder in the install directory.
file(COPY aead config core hybrid mac signature subtle util
     DESTINATION ${TINK_INCLUDE_DIR}/tink
     FILES_MATCHING PATTERN "*.h")

# Similarly, copy the top-level header files.
file(GLOB top_level_headers RELATIVE ${CMAKE_CURRENT_SOURCE_DIR} "*.h")
file(COPY ${top_level_headers}
     DESTINATION ${TINK_INCLUDE_DIR}/tink)

include_directories(${TINK_INCLUDE_DIR})
add_subdirectory(hybrid)
add_subdirectory(subtle)
add_subdirectory(util)

add_library(tink_foo
            core/cleartext_keyset_handle.cc
            core/json_keyset_reader.cc
            core/keyset_handle.cc)
target_link_libraries(tink_foo
                      tink_hybrid_foo)
