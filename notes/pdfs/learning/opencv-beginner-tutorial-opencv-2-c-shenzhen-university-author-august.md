# OpenCV Beginner Tutorial (OpenCV 2, C++), Shenzhen University author, August 2012

<!-- source: https://github.com/kindow/OpenCV -->
<!-- section: learning/vision-courses -->
<!-- about: Short 2012 beginner booklet on OpenCV 2 in C++: build errors, the Mat class, pixel access, and image and video input and output. -->

A 51-page beginner booklet on OpenCV 2 in C++ by a Shenzhen University author. It is general teaching material, not tied to RoboMaster. It is old: it uses Visual Studio 2010 and constants such as CV_BGR2GRAY that newer OpenCV versions renamed. Page 1 states a Creative Commons BY-SA 4.0 license.

[Chinese PDF](https://raw.githubusercontent.com/kindow/OpenCV/master/OpenCV%E5%85%A5%E9%97%A8%E6%95%99%E7%A8%8B.pdf) · [Repo](https://github.com/kindow/OpenCV) · 51 pages

## Key points

- Scope is narrow: C++ build basics, the Mat image class, and reading or writing images and video. Canny edge extraction is the only vision algorithm shown, so there is nothing on contours, camera calibration or armor plate detection.
- Build errors are sorted by stage. A missing header (C1083) means a misspelled name or an unset include path; an unresolved external symbol (LNK2019) means the OpenCV .lib files were not added to the linker inputs.
- A cvtColor crash complaining about scn==3||scn==4 often just means the image file was not found. imread returns an empty Mat instead of failing, so check empty() after every load.
- Three ways to visit every pixel are compared: at() is the most readable but slow, iterators are safer than pointers, and row pointers from ptr() are the fastest but have no type or bounds checks.
- Color images are stored in BGR order, not RGB. Scalar(0,0,255) is therefore pure red, and an 8-bit color pixel is read as a Vec3b.
- Assigning a Mat, or taking a row, column or region of interest, copies only the header. The new object shares pixels with the original through a reference count, so it is fast, but editing one changes the other.
- Reading a uchar image with at<double>() compiles without warning and returns wrong data or crashes at random. Mat_<uchar> fixes the element type at declaration and prevents this mistake.
- File format advice: PNG is preferred because it is lossless and compressed (level 0-9, default 3). JPEG loses detail (quality 0-100, default 95). imwrite overwrites existing files without asking.
- An .avi extension does not guarantee a video will open; the codec decides. When writing video, try another FOURCC such as MJPG, XVID or DIVX if creation fails, and keep each frame the same size as declared.
- One code comment is wrong: it describes waitKey(30) as a 30 second wait, but the argument is in milliseconds.

## Where to look

| Pages | Topic |
|---|---|
| 5-12 | Edit, compile, link and run; headers, libraries, command-line arguments |
| 13-18 | Common compile, link and runtime errors with fixes |
| 19-20 | OpenCV history and BSD license |
| 21-26 | How images are stored; creating Mat objects |
| 26-32 | Pixel types and three ways to loop over pixels |
| 32-34 | Rows, columns, ranges, regions of interest, diagonals |
| 34-38 | Matrix expressions and the typed Mat_ class |
| 38-40 | Mat memory sharing and reference counting |
| 40-43 | Printing matrices; converting to and from IplImage and CvMat |
| 44-46 | Reading and writing image files, Canny example |
| 47-49 | Reading video files or a camera |
| 49-51 | Writing video files |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
