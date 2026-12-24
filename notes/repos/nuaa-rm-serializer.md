# nuaa-rm/serializer: header-only C/C++ serialization library, ChangKongYuFeng (NUAA), 2022

<!-- source: https://github.com/nuaa-rm/serializer -->
<!-- section: embedded/frameworks -->
<!-- about: Header-only C/C++ library from the NUAA team that packs and unpacks structs for embedded-to-computer links or saved data, using macros instead of generated code. -->

A small header-only library from the Nanjing University of Aeronautics and Astronautics team that packs C or C++ structs into bytes and restores them, for links between an embedded controller and an onboard computer or for saved data. It is not tied to a robot type. The README documents the C, C++ and variable-length array APIs, but not the ring buffer.

[Repository](https://github.com/nuaa-rm/serializer) · C · Changkong Yufeng (Nanjing University of Aeronautics and Astronautics) · 2022 · license: GPL-3.0 · last change 2022-07-28

## What you need

- A C or C++ compiler (required language standard not stated)
- `pp.h` and `serialize.h` in your project
- `stack.h` only if you need variable-length arrays in C

## Build and run

1. Add `pp.h` and `serialize.h` to your project. For variable-length arrays in C, also include `stack.h`, always after `serialize.h`.
2. For a struct with no pointers, write `SERIALIZE_OBJ_DEF(test)` after the type definition. This copies the whole struct as memory.
3. For a struct with pointers, or to send only some members, use `SERIALIZE_DEF(test, a, b)` in C++ or `SERIALIZE_DEF(test, (int, a), (float, b))` in C. C++ also accepts the C form.
4. In C++, call `SERIALIZE(obj, buf)` to append to a `std::string`, and `DESERIALIZE(obj, buf)` to read from its front. Reading removes the used bytes from the string.
5. In C, call `SERIALIZE(test)(&obj, buf, &n)` and `DESERIALIZE(test)(&obj, buf, &n)`. `n` returns the valid length written or the number of bytes read.
6. For a C variable-length array, declare `STACK_DEF(type)` and create it with `STACK_INIT(type, max)`. Edit it with `STACK_PUSH`, `STACK_INSERT` and `STACK_POP`, then free it with `STACK_DEINIT(type)(&s)`.
7. When deserializing a C variable-length array, pass an object that has not been initialized. The library allocates it to the size found in the data.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/nuaa-rm/serializer/blob/master/README.md) | Quick start, C++ API, C API, variable-length array API and implementation notes, in Chinese |
| [`serialize.h`](https://github.com/nuaa-rm/serializer/blob/master/serialize.h) | Main library header |
| [`pp.h`](https://github.com/nuaa-rm/serializer/blob/master/pp.h) | Preprocessor macro helpers, modeled on the Boost preprocessor library |
| [`stack.h`](https://github.com/nuaa-rm/serializer/blob/master/stack.h) | Optional variable-length array type for C |
| [`main.cpp`](https://github.com/nuaa-rm/serializer/blob/master/main.cpp) | C++ usage example |
| [`main.c`](https://github.com/nuaa-rm/serializer/blob/master/main.c) | C usage example |
| [`ringBuffer.h`](https://github.com/nuaa-rm/serializer/blob/master/ringBuffer.h) | Ring buffer header, not described in the README |
| [`exampleRingBuf.c`](https://github.com/nuaa-rm/serializer/blob/master/exampleRingBuf.c) | Ring buffer example in C, going by its name |
| [`exampleRingBuf.cpp`](https://github.com/nuaa-rm/serializer/blob/master/exampleRingBuf.cpp) | Ring buffer example in C++, going by its name |
| [`CMakeLists.txt`](https://github.com/nuaa-rm/serializer/blob/master/CMakeLists.txt) | CMake build file, not described in the README |

## Good to know

- Fields are declared with macros in the source, so there is no separate code generation step or project setup as with protobuf.
- The C++ side uses overloads and templates, and already handles common numeric types plus vector, list and map.
- The C side generates separate `SERIALIZE_` and `DESERIALIZE_` functions for each type, with no polymorphism, for compatibility.
- Member-by-member mode (`SERIALIZE_DEF`) does not support fixed-length arrays, because the macros cannot get the array length.
- Variable-length arrays are written as an int length followed by the elements. The C version allocates memory for the array, so check that this suits your firmware.
- The README does not mention packet headers, checksums, byte order or struct padding. Check these before linking two different processors, especially with the memory-copy mode.
- The README gives no build commands, supported compilers or boards, test results or speed figures.
- License is GPL-3.0. Read its terms before including the headers in code you plan to distribute.
- The last change was on 2022-07-28, under three weeks after the repository was created on 2022-07-09.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
