# Langya Team (HUST) 2024 Algorithm Group Recruiting Tasks, Non-SLAM Track

<!-- source: https://github.com/miracle-201/RM2024_Algorithm -->
<!-- section: team-admin/recruiting -->
<!-- about: Two-level take-home test for vision recruits, from C++ sorting and matrix classes to armor light bar detection and tracking in OpenCV. -->

Take-home assignment from September 2023 for people applying to the algorithm group of the Langya (Wolf Fang) team, Huazhong University of Science and Technology, 2024 season. The PDF is only the task sheet: the test images and video are separate files, and the source repository is described as holding solutions.

[Chinese PDF](https://raw.githubusercontent.com/miracle-201/RM2024_Algorithm/master/RM2024%E7%8B%BC%E7%89%99%E7%AE%97%E6%B3%95%E7%BB%84%E6%8B%9B%E6%96%B0%E8%80%83%E6%A0%B8%EF%BC%88%E9%9D%9ESLAM%E6%96%B9%E5%90%91%EF%BC%89.pdf) · [Repo](https://github.com/miracle-201/RM2024_Algorithm) · 7 pages · Langya (Wolf Fang) Team, Huazhong University of Science and Technology · 2024

## Key points

- Two difficulty levels: first-year students do the basic set, second-year and above do the advanced set. Applicants may skip around, and unfinished tasks should still be handed in with a report.
- Grading material is more than code: each task needs a write-up of key variables and logic plus screenshots of the required output. An overview file lists the finished tasks and the development environment. The deadline was 30 September, 11:59 pm.
- Basic set, C++ part: hand-write a bubble, insertion or quick sort on 10 random integers and print every pass, then build an integer matrix class with add, subtract, multiply and error messages for invalid input.
- Basic set, image part: load a 50x50 matrix from a text file, apply a 0/1 mask with the applicant's own matrix class, then install OpenCV and show the same data as an 8-bit grayscale Mat.
- Basic bonus task: threshold a car photo by BGR channel until ideally only the license plate stays white, then add sliders to tune the thresholds live.
- Advanced set, math part: a matrix class with dynamic memory and inversion, then a 3D rotation and translation computed both the ordinary way and with homogeneous coordinates.
- Advanced contour task: extract all contours from a QR code image and pick out the inner square of the top-left corner marker.
- Main advanced task: detect red and blue armor plate light bars in a photo, ignoring the horizontal health bar, and draw numbered bounding boxes. Applicants then run it on a video, explain bad frames and try to improve the result.
- Advanced bonus task: start an OpenCV tracker on the blue number 3 robot at frame 21, compare it with the detector on each frame, re-initialize it from detections, and merge both into one final box.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Rules, levels, deadline and hand-in format |
| 2-4 | Basic set: sorting, matrix class, masking, OpenCV Mat, thresholding bonus |
| 4-5 | Advanced set: matrix class, coordinate transforms, QR code contours |
| 5 | Armor plate light bar detection task |
| 5-6 | Bonus: combining a tracker with the detector |
| 6-7 | OpenCV documentation tip and homogeneous coordinates explanation |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
