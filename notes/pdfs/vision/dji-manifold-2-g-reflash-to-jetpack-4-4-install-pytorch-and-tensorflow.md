# DJI Manifold 2-G: reflash to JetPack 4.4, install PyTorch and TensorFlow (Lichuang, 2021)

<!-- source: https://bbs.robomaster.com/article/8430 -->
<!-- section: vision/deployment -->
<!-- about: Short guide to reflashing a DJI Manifold 2-G to JetPack 4.4 and installing PyTorch 1.9.0 and TensorFlow 2.3.1 with GPU support. -->

A 6-page setup guide from August 2021 by a member of the Lichuang RM team for DJI's Manifold 2-G onboard computer (Jetson TX2). It covers reflashing, SSH, PyTorch and TensorFlow. The software versions are old, so it mainly helps teams that still own this computer.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/12/225819hej7i7rxx77d57fi.attach/%E5%A6%99%E7%AE%97%E9%85%8D%E7%8E%AF%E5%A2%83%E6%8C%87%E5%8D%97.pdf) · [Forum post](https://bbs.robomaster.com/article/8430) · 6 pages · Lichuang RM · 2021

## Key points

- Reason to reflash: the Manifold 2-G ships with JetPack 3.3 and Ubuntu 16.04, which did not meet the author's needs. The target is JetPack 4.4 with Ubuntu 18.04.
- You need DJI's beta system image (about 6 GB, V0.4.4.0). The guide gives a Baidu download link and says you can also email DJI after-sales support to ask for the image.
- The flashing host is an Ubuntu 16.04 machine. The author uses a VMware virtual machine and advises at least 100 GB of disk, because building the image takes a lot of space.
- Recovery mode: attach the accessory to the expansion IO and connect the host to the USB 3.0 micro-B port. Hold RCV while applying power, press RST too, then release both after 2 seconds. Check with lsusb on the host.
- Flashing: unpack the image archive, enter its Linux_for_Tegra folder and run "sudo ./flash.sh jetson-tx2 mmcblk0p1". Reboot the Manifold when it reports success.
- After flashing, install and restart the OpenSSH service so you can log in over Wi-Fi without a screen. "sudo nvpmodel -m 0" turns on high-performance mode.
- PyTorch: the new system has only Python 2, so install Python 3.6 and pip3 first. The author then installs NVIDIA's prebuilt torch 1.9.0 wheel for cp36 aarch64, plus torchvision.
- Library errors: if importing torch fails on a missing library, install the matching apt development package; the author needed libopenblas-dev. Pillow also needs several image and font packages installed first.
- TensorFlow: the author picked 2.3.1+nv20.12 from NVIDIA's JetPack 4.4 package index, with pinned versions such as numpy 1.16.1 and h5py 2.9.0. A command for TensorFlow 1.15 is also given.
- Final checks: torch.cuda.is_available() and tf.test.is_built_with_cuda() should both return True. The guide takes the second as proof that CUDA works. Our caution: it only shows that TensorFlow was built with CUDA, not that the GPU works at run time.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Required image, host machine and downloads |
| 2 | Entering recovery mode |
| 3 | Flashing commands |
| 4 | SSH, high-performance mode, Python 3 and Pillow |
| 5 | PyTorch install, check and missing-library fix |
| 5-6 | TensorFlow install and check |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
