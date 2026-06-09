cmake_minimum_required(VERSION 3.10)
project(myproject C)
set(CMAKE_C_STANDARD 11)
add_executable(myapp
src/main.c
src/func.c
)
