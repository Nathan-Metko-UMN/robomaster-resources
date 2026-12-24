# MATLAB Basics and Applications: general Chinese textbook (MATLAB 7.x era), shared in 2016

<!-- source: https://bbs.robomaster.com/article/2545 -->
<!-- section: learning/books -->
<!-- about: General Chinese MATLAB and Simulink textbook from the MATLAB 7.x era, with worked examples and labs but no RoboMaster content. -->

A 284-page general MATLAB and Simulink textbook in Chinese, shared on a forum in 2016. It is not written by a RoboMaster team and the parts we read have no robot content. It is old: it describes MATLAB 7.1 (2005) as the latest release, so menus and some functions differ today.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201605/15/115743nimg1xxp14f4mgjh.attach/MATLAB%E5%9F%BA%E7%A1%80%E5%8F%8A%E5%85%B6%E5%BA%94%E7%94%A8%E6%95%99%E7%A8%8B_IT168%E6%96%87%E5%BA%93%281%29.pdf) · [Forum post](https://bbs.robomaster.com/article/2545) · 284 pages

## Key points

- Eight chapters run from the interface through matrices, numerical methods, structs and cells, symbolic math, programming and plotting to Simulink. Most have exercises, and an appendix adds step-by-step lab sessions.
- An English reader can follow much of it from the code alone: numbered examples show the typed commands and printed output. The explanations and code comments are in Chinese.
- For control work, the most relevant parts are the ODE solvers (PDF pages 103-110), Laplace and Z transforms (154-157) and Simulink (222-256). We saw no chapter on PID, state space or LQR design.
- The Euler example shows why solver choice matters. With a 0.1 step, the value at x = 1 is 1.7848 with basic Euler and 1.7379 with improved Euler, against an exact 1.7321.
- In a second ODE example, ode23 and ode45 both match the exact answer to four decimals (0.2910 at x = 1), while improved Euler gives 0.2924.
- The interpolation example uses engine temperature against time. At 2.5 s, linear gives 64, cubic 64.6 and spline 66.9 degrees C, so the method changes the answer when data is sparse.
- Linear systems are solved by matrix division, elimination, Jacobi, Gauss-Seidel, over-relaxation and conjugate gradient. The book rates conjugate gradient among the best for large sparse positive definite systems; its example converges in 4 iterations.
- The Simulink chapter covers source and sink blocks, signal lines, scopes and solver settings. The default maximum step is the simulation time divided by 50, which the book warns can be too coarse for long runs.
- The most complete Simulink example we saw is a second-order RLC circuit. Changing R, L and C shows critically damped, overdamped, underdamped and sustained oscillation step responses, with three ways to export the data.
- Our caution: some code is out of date. Passing whole equations to sym() as text fails in current MATLAB, quad() has been replaced by integral(), and .mdl is the older Simulink file format. For a beginner, current English MathWorks material is an easier start.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Table of contents |
| 4-23 | MATLAB interface, workspace, search path, common commands |
| 24-68 | Variables, vectors, matrices, arrays, strings |
| 69-85 | Polynomials, interpolation, curve fitting, least squares |
| 86-102 | Numerical calculus, linear systems, sparse matrices |
| 103-111 | ODE solvers: Euler, Runge-Kutta, ode23 and ode45 |
| 112-135 | Structure arrays and cell arrays |
| 136-151 | Symbolic math: simplification, limits, derivatives, integrals |
| 152-164 | Fourier, Laplace and Z transforms; symbolic equation solving |
| 165-192 | M-files, functions, loops, file I/O, classes, debugging |
| 193-221 | 2D and 3D plots, images, plotting functions |
| 222-243 | Simulink: building models, source and sink blocks |
| 244-249 | Simulink solver and data export settings |
| 250-256 | Simulink worked examples, including the RLC circuit |
| 257-284 | Appendix: lab exercises |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
