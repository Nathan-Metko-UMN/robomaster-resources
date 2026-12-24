# CSU FYT Vision Training 5: Advanced C++ (Central South University, 2024 season)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Short C++ lesson for new vision members covering RAII, STL vector, smart pointers and lambdas, with a build-your-own-Vector homework and test program. -->

Fifth lesson in the 2024-season vision group training of team FYT, Central South University. A 12-page C++ primer that assumes basic knowledge of classes: RAII, STL, memory, smart pointers, C++11 features and a homework task. It is general C++, with no RoboMaster-specific code.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD5-C%2B%2B%E8%BF%9B%E9%98%B6.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 12 pages · FYT, Central South University · 2024

## Key points

- Class design is taught through two cases: an array whose size must not be edited from outside, and a student record whose ID must update whenever name or class changes. Rule: if changing one member forces another to change, make them private and use setters.
- RAII is recommended as a good way to avoid memory leaks, since C++ has no garbage collector: allocate in the constructor, free in the destructor, which runs automatically when the object is destroyed.
- The STL part names all six component types but only teaches vector: initialization, push/pop, three ways to loop, plus sort and find. Other containers are left to self-study.
- Memory section: the stack is only a few MB and is freed automatically, so large arrays inside a function can overflow it. Put them on the heap with new, and release them with delete.
- Smart pointers: shared_ptr counts its owners, unique_ptr has one owner and can be moved but not copied, weak_ptr does not raise the count. A short program prints use_count at each step.
- C++11 features covered: auto, range-based for, constexpr as a typed replacement for #define constants, and lambdas with capture by value or by reference, used with for_each and sort.
- Multithreading gets only a producer/consumer example with two threads and a mutex. The authors say the topic is too large for this lesson, so vision threading needs another source.
- Homework: write a template Vector class with automatic growth, push_back, pop_back, size, empty and operator[]. The supplied test compares it with std::vector over 1,000,000 elements and times insert, delete and access.
- Some snippets will not compile or run as printed: a parameter named class, a size() declared void that returns a value, a srd:: typo, and std::erase called with iterators where std::remove_if plus v.erase is needed.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Class design, encapsulation and RAII |
| 3-5 | STL overview, vector, iterators, sort and find |
| 5-7 | Stack, heap and smart pointers |
| 7-9 | auto, range-based for, constexpr, lambdas |
| 9-10 | Producer/consumer thread example |
| 10-12 | Homework: custom Vector class and benchmark code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
