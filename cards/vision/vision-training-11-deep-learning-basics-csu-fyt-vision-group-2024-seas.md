# Vision Training 11: Deep Learning Basics, CSU FYT vision group, 2024 season

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Deep learning primer from CSU's FYT vision course: regression to CNNs, a Fashion MNIST homework task, and CUDA 11.8 and PyTorch setup on Ubuntu. -->

Lesson 11 of the vision training course that Central South University's FYT team ran for the 2024 season, dated December 2023. It is a general deep learning primer that leans on the textbook Dive into Deep Learning, plus a CUDA and PyTorch setup guide for Ubuntu. It has no RoboMaster-specific models or data.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD11-%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 26 pages · FYT, Central South University · 2024

## Key points

- Scope: supervised, unsupervised and reinforcement learning, then linear and softmax regression, gradient descent, multilayer perceptrons and convolutional networks. English readers can get the same theory from the English edition of Dive into Deep Learning.
- Homework is a ready-made recruit exercise: build a linear network, multilayer perceptron or CNN in PyTorch, train it on Fashion MNIST, and hand in a notebook with the results and hyperparameters.
- Why CNNs for images: a fully connected layer on a megapixel video frame needs about a million inputs, which costs too much. Convolution instead relies on translation invariance and locality.
- CNN details covered: small, odd-sized kernels with padding limit the loss of edge pixels, 1x1 convolutions change the channel count and add nonlinearity through the activation, and pooling keeps the channel count unchanged.
- Training advice: a local optimum or approximate solution is usually good enough. Batch size and learning rate are set by hand and tuned on a separate validation set. ReLU is the default activation because it is simple and eases vanishing gradients.
- GPU driver: the authors say to install it through Ubuntu's update manager, not the command-line recipes found on Chinese forums. A bad install can leave the desktop unable to display. Check the result with nvidia-smi.
- CUDA: they recommend 11.8 over the newest release, which may not work with PyTorch, and the runfile installer over the deb package. Check with nvcc --version. This advice dates from late 2023, so check current PyTorch support first.
- cuDNN is installed by copying its header and library files into the CUDA folder and adding read permission; the commands are given. For PyTorch, they pick a matching wheel by hand, since a direct download in China often gets the wrong build.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Core parts: data, model, objective function, optimizer |
| 3-5 | Types of learning, short history of deep learning |
| 6-8 | Linear regression and single-layer networks |
| 8-10 | Softmax regression and cross-entropy loss |
| 10-11 | Standard datasets by task, homework assignment |
| 11-15 | Gradient descent, saddle points, optimizers, hyperparameters |
| 15-18 | Multilayer perceptrons, ReLU and sigmoid |
| 18-19 | Overfitting and dropout |
| 19-24 | Convolution, padding, stride, channels, pooling |
| 24-26 | NVIDIA driver, CUDA 11.8, cuDNN, Anaconda, PyTorch setup |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
