cmake_minimum_required(VERSION 3.10)
project(myproject C)
set(CMAKE_C_STANDARD 11)
include_directories(include)
add_executable(bai5
src/main.c
src/fun1.c
src/fun2.c
src/fun3.c
)
# Include zlib headers
target_include_directories(bai5
PRIVATE
${CMAKE_SOURCE_DIR}/include
$ENV{HOME}/OSS/zlib/include
)
# Link zlib library
target_link_directories(bai5
PRIVATE
$ENV{HOME}/OSS/zlib/lib
)
target_link_libraries(bai5
PRIVATE
z
)
