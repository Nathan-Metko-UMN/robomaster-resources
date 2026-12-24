# C++ Concurrency in Action: Chinese translation of the C++11 multithreading book

<!-- source: https://bbs.robomaster.com/article/7053 -->
<!-- section: learning/books -->
<!-- about: Chinese translation of Anthony Williams' book on C++11 threads, mutexes, atomics and lock-free data structures; general programming, no robot content. -->

A 620-page Chinese translation of Anthony Williams' general programming book on C++11 threads, shared in a RoboMaster forum post dated 2020-02-13. It has no robot content. English readers should get the original from Manning; this PDF only helps Chinese readers. This note is based on shortened text of pages 2-262.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202002/13/124747xgujuzuc4ah4bu9l.attach/Cpp_Concurrency_In_Action.pdf) · [Forum post](https://bbs.robomaster.com/article/7053) · 620 pages

## Key points

- Reading order: chapters 1-4 cover the standard library tools, chapter 5 the memory model and atomics, chapter 6 lock-based data structures, chapter 7 lock-free ones. Chapter 8 is about designing threaded code, and appendix D is a class reference.
- Every std::thread must be joined or detached before it is destroyed. If a detached thread uses a function's local variables after that function has returned, the behavior is undefined. The book wraps join() in a small guard class so it also runs when an exception is thrown.
- Thread arguments are copied by default, even if the function takes a reference. Passing a pointer to a local char buffer and then detaching can leave it dangling, so convert to std::string first.
- hardware_concurrency() is only a hint and may return 0. In that case the parallel sum example falls back to 2 threads. It also sets a minimum block of work per thread, and starts one thread fewer than planned because the calling thread also works.
- A mutex does not help if a pointer or reference to the protected data escapes the lock. Interfaces can race too: separate top() and pop() calls on a stack are unsafe, so the book merges them into one call.
- To avoid deadlock, take several mutexes together with std::lock, or enforce a fixed order with a hierarchical mutex. Hold locks briefly: copy the data out, unlock, process, then lock again to write the result.
- The most reusable piece for robot code is the thread-safe queue built on a mutex and condition variable, with blocking wait_and_pop() and non-blocking try_pop(). It would suit a producer and consumer pair such as camera capture and detection (our example, not the book's).
- For timeouts, the wait example uses steady_clock with a 500 ms limit. system_clock can be adjusted while the program runs, so it is a poor base for measuring intervals.
- Atomics default to sequentially consistent ordering, the easiest to reason about and the most expensive. The author strongly advises against relaxed ordering unless it is really needed.
- Lock-free structures survive a thread dying mid-operation, but freeing memory safely is hard. The book compares counting threads in pop(), hazard pointers and split reference counts.

## Where to look

| Pages | Topic |
|---|---|
| 2-4 | Table of contents |
| 9-10 | Roadmap of the chapters |
| 12-25 | Ch. 1: why use concurrency, first threaded program |
| 26-48 | Ch. 2: starting, joining, detaching and moving threads |
| 49-87 | Ch. 3: mutexes, race conditions, deadlock |
| 88-98 | Ch. 4: condition variables and thread-safe queue |
| 99-111 | Futures, async, packaged tasks, promises |
| 112-118 | Clocks and timeouts |
| 119-131 | Parallel quicksort, message passing, ATM example |
| 132-149 | Ch. 5: memory model and atomic types |
| 150-181 | Memory ordering and fences |
| 182-206 | Ch. 6: lock-based stack and queues |
| 207-218 | Lock-based lookup table and linked list |
| 219-251 | Ch. 7: lock-free stack and memory reclamation |
| 252-262 | Lock-free queue (section continues past the pages read) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
