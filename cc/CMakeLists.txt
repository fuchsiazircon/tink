# Copyright 2018 The Fuchsia Authors. All rights reserved.
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

# Copy the .h files from subdirectories to the include folder in the install directory.
file(COPY aead config core hybrid mac signature subtle util
     DESTINATION ${CMAKE_INSTALL_PREFIX}/include/tink
     FILES_MATCHING PATTERN "*.h")

# Similarly, copy the top-level header files.
file(GLOB top_level_headers RELATIVE ${CMAKE_CURRENT_SOURCE_DIR} "*.h")
file(COPY ${top_level_headers}
     DESTINATION ${CMAKE_INSTALL_PREFIX}/include/tink)

include_directories(${CMAKE_INSTALL_PREFIX}/include)
add_subdirectory(util)
