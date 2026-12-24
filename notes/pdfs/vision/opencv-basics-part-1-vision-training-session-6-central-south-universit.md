# OpenCV Basics, Part 1: Vision Training Session 6 (Central South University FYT, 2024 season)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Beginner OpenCV C++ handout from Central South University's FYT team: cv::Mat, image and camera input, color spaces, channel splitting and a red-extraction exercise. -->

A 13-page beginner handout on OpenCV in C++, from the FYT team's vision group training for the 2024 season. It covers image storage, file and camera input, color spaces and channel operations, and ends with a red-extraction exercise.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD6.1-OpenCV1.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 13 pages · FYT, Central South University · 2024

## Key points

- Image types: in names like CV_8UC3, the number is bits per channel, the letter is the data type and the final digit is the channel count. So a CV_8UC1 pixel takes 1 byte and a CV_32FC3 pixel takes 12 bytes.
- Copying: plain assignment of a cv::Mat shares the same memory, so editing one image changes the other. Use clone() or copyTo() for an independent copy; a short code example shows the difference.
- Error to watch for: page 2 says size() returns (rows, cols) and prints (480, 640). cv::Size is actually width then height, and the handout's own page 3 example prints [640x480].
- Display: the handout warns that imshow() alone may show nothing, because the window closes right after the call. Follow it with waitKey(): 0 waits for a key press, 500 waits up to 500 ms, and the return value is the key's ASCII code, or -1 if no key was pressed.
- Video: cv::VideoCapture opens either a file or a camera (index 0 is the default camera). The sample checks isOpened(), then loops on read() with a 10 ms wait, which the authors describe as 100 frames per second.
- Color: OpenCV loads color images as BGR, not RGB. The authors say that in real projects they use HSV mainly for its V channel, to get brightness.
- Grayscale conversion is one-way. COLOR_GRAY2BGR only copies the gray channel three times and does not bring the colors back.
- Channel demo: the code splits an image into B, G and R, sets blue to zero and merges again, which gives a yellow-tinted picture.
- Homework: extract the red blocks from a supplied image and output a binary image with red areas white and everything else black. The input and expected output are pictured, but no solution is given.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | cv::Mat types, creation, pixel access, resizing, copying |
| 3-5 | Reading, showing and saving images |
| 6 | Windows, video files and cameras |
| 7-8 | Color spaces and cvtColor |
| 9-10 | Channels, split and merge |
| 11-13 | Homework: extract red blocks |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
