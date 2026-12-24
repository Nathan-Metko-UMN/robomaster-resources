# Vision recruiting test solutions, overview: Langya team, HUST, 2024 season

<!-- source: https://github.com/miracle-201/RM2024_Algorithm -->
<!-- section: team-admin/recruiting -->
<!-- about: Short overview of one applicant's solutions to the HUST Langya team's 2024 algorithm recruiting test, from sorting to light bar detection. -->

A 4-page overview by an applicant to the Langya (Wolf Fang) team at Huazhong University of Science and Technology, explaining their answers to the algorithm group's 2024 recruiting test. It is a guide to the code in the RM2024_Algorithm repository, written in autumn 2023.

[Chinese PDF](https://raw.githubusercontent.com/miracle-201/RM2024_Algorithm/master/Instruction.pdf) · [Repo](https://github.com/miracle-201/RM2024_Algorithm) · 4 pages · Langya (Wolf Fang), Huazhong University of Science and Technology · 2024

## Key points

- The test has one beginner task (sorting) and four advanced ones: a matrix class, a coordinate transform using that class, OpenCV setup with contour detection, and light bar detection. It is a usable model for a vision recruiting test.
- Sorting (Sorts.cpp): the applicant implemented bubble, insertion and quick sort, and outlines how each works.
- Matrix class (Matrix.cpp): stores doubles through a 2D pointer with dynamic memory, overloads +, - and *, and adds inversion, identity and print functions. The user types in two matrices to test it.
- Coordinate transform (Vector_transform.cpp): reuses the matrix class to apply a rotation R and then a translation t to a vector a. The applicant prepared with the rigid-body motion chapter of the book '14 Lectures on Visual SLAM'.
- Contour detection (Contour_detect.py): HSV conversion, Canny edges, then approxPolyDP. Limits on vertex count, area and position isolate the inner square of a QR code's top-left marker.
- Light bars in a still image (Light_recognition.cpp): a trackbar selects manual HSV tuning (0), a red preset (1) or a blue preset (2).
- Light bars in video (mp4_Light_recognition.cpp): brightness, saturation and contrast are adjusted first, and only red and blue presets remain. Detection limits were retuned because the robots are far from the camera.
- The overview gives no HSV values, thresholds, accuracy or speed results. It refers to a separate ReadMe.pdf for usage notes on each task.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task list and sorting |
| 2 | Matrix class and coordinate transform |
| 3 | OpenCV setup, contour detection, light bars in a still image |
| 4 | Light bar detection in video |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
