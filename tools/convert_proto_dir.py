#!/bin/python3

import sys
import os.path

class BazelEnv(object):
  def __init__(self):
    self.proto_libs = []


  def _strip_suffix(self, name):
    if not name.endswith('_proto'):
      raise Exception('Unexpected proto_library name: "{}" does not end with "_proto"'.format(name))
    return name[:-6]

  def proto_library(self, name, srcs, deps=None, **kwargs):
    name = self._strip_suffix(name)
    if deps is None:
      deps = []
    deps = [self._strip_suffix(dep)[1:] for dep in deps]

    self.proto_libs.append(dict(name=name, deps=deps, srcs=srcs))

  def get_globals(self):
    gs = { 'proto_library': self.proto_library}
    do_nothing = [
        'load',
        'licenses',
        'package',
        'cc_proto_library',
        'java_proto_library',
        'java_lite_proto_library',
        'go_proto_library',
        'objc_proto_compile',
        'filegroup',
        'tink_objc_proto_library',
        ]

    for f in do_nothing:
      gs[f] = lambda *args, **kwargs: None

    return gs

def main(args):
  if len(args) != 2:
    print('usage: {} proto_directory'.format(args[0]))
    print('')
    print('proto_directory is expected to contain a BUILD.bazel file.')
    return 1

  dir_path = args[1]
  if not os.path.isdir(dir_path):
    print('{} is not a directory.'.format(dirname))
    return 1

  bazel_path = os.path.join(dir_path, 'BUILD.bazel')
  if not os.path.isfile(bazel_path):
    print('{} is not a file.'.format(bazel_path))
    return 1

  fp = open(bazel_path, 'r')
  bazel = fp.read()

  env = BazelEnv()
  exec(bazel, env.get_globals())
  write_gn(env.proto_libs, dir_path)
  write_cmake(env.proto_libs, dir_path)

def write_cmake(proto_libs, dir_path):
  "Write the CMakeLists.txt file."
  cmake_path = os.path.join(dir_path, 'CMakeLists.txt')
  fp = open(cmake_path, 'w')

  macro = """\
macro(common_protobuf_cpp_lib PROTO)
  set(_lib_name "tink_proto_${PROTO}_lib")

  string(TOUPPER "${PROTO}" _proto_upper)
  set(_hdrs_out "TINK_${_proto_upper}_PROTO_HDRS")

  tink_make_protobuf_cpp_lib(${_lib_name} ${_hdrs_out} ${PROTO})
  foreach(lib ${ARGN})
    target_link_libraries(${_lib_name} tink_proto_${lib}_lib)
  endforeach()
endmacro()

"""

  fp.write(macro)
  for lib in proto_libs:
    args = [lib['name']] + lib['deps']
    fp.write('common_protobuf_cpp_lib({})\n'.format(' '.join(args)))

def write_gn(proto_libs, dir_path):
  "Write the BUILD.gn file."
  gn_path = os.path.join(dir_path, 'BUILD.gn')
  fp = open(gn_path, 'w')
  fp.write('import("//third_party/protobuf/proto_library.gni")\n')

  for lib in proto_libs:
    fp.write('\n'.join(gn_lib(lib['name'], lib['srcs'], lib['deps'])) + '\n')
  fp.close()

def gn_lib(name, srcs, deps):
  lines = [
      '',
      'proto_library("{}") {{'.format(name + '_proto'),
      '  cc_generator_options = "lite"',
      '  proto_in_dir = "//third_party/tink"',
      '  extra_configs = [ "//third_party/tink/cc:tink_config" ]',
      ]

  lines.append('  sources = [')
  for src in srcs:
    lines.append('    "{}",'.format(src))
  lines.append('  ]')

  if deps:
    lines.append('  deps = [')
    for dep in deps:
      lines.append('    ":{}_proto",'.format(dep))
    lines.append('  ]')
  lines.append('}')

  return lines

if __name__ == '__main__':
  sys.exit(main(sys.argv))
