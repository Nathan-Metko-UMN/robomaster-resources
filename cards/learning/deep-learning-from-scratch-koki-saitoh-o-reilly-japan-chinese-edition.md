# Deep Learning from Scratch (Koki Saitoh, O'Reilly Japan), Chinese edition, 2018

<!-- source: https://github.com/QHaoooLG/Robomaster_QIQI -->
<!-- section: learning/books -->
<!-- about: Chinese edition of a beginner textbook that builds neural networks and CNNs from scratch in Python and NumPy, with public example code. -->

Chinese edition of a 2016 Japanese beginner textbook that builds neural networks in Python with little beyond NumPy. It is a general commercial book, not RoboMaster material; a team's vision file collection included it. The ebook's notice limits it to the buyer's personal use.

[Chinese PDF](https://raw.githubusercontent.com/QHaoooLG/Robomaster_QIQI/resource/%E3%80%8A%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0%E5%85%A5%E9%97%A8%EF%BC%9A%E5%9F%BA%E4%BA%8EPython%E7%9A%84%E7%90%86%E8%AE%BA%E4%B8%8E%E5%AE%9E%E7%8E%B0%E3%80%8B%E9%AB%98%E6%B8%85%E4%B8%AD%E6%96%87%E7%89%88.pdf) · [Repo](https://github.com/QHaoooLG/Robomaster_QIQI) · 314 pages

## Key points

- Good for learning how a detector's network works inside. It does not teach Caffe, TensorFlow or Chainer, GPU speed-up, or recent research, so it will not help you train or deploy an armor plate model directly.
- The example code is public at github.com/oreilly-japan/deep-learning-from-scratch, in folders by chapter (ch01 to ch08). An engineer who cannot read Chinese can get much of the value by running that code.
- Gradients are taught twice: first by numerical differentiation (central difference, step 1e-4), which is slow but simple, then by backpropagation. The slow version is kept as a check that the fast one is correct.
- Backpropagation is explained with computational graphs and a shopping-bill example, then coded as layers (ReLU, Sigmoid, Affine, Softmax-with-Loss) that each have a forward and a backward method.
- Weight initialization advice: He initialization for ReLU, Xavier for sigmoid or tanh. In a 5-layer ReLU test, Gaussian weights with a standard deviation of 0.01 did not learn at all.
- Compares SGD, Momentum, AdaGrad and Adam. On MNIST the last three learned faster than SGD, but the author says no optimizer is best for every problem.
- Overfitting is forced on purpose with 300 MNIST images and a 7-layer network, then reduced with weight decay and Dropout. For hyperparameters, it recommends random sampling on a log scale over grid search.
- MNIST test accuracy rises through the book: 93.52% with a small pre-trained fully connected network, 98.96% with a simple CNN, and 99.38% with a deeper CNN using 3x3 filters, ReLU, Dropout, He initialization and Adam.
- Training the deep network takes about half a day or more by the author's estimate, so trained weights are supplied (ch08/deep_conv_net_params.pkl).
- The CNN chapter covers padding, stride, the output-size formula and pooling. It also shows how im2col turns convolution into one matrix multiplication, which is faster but uses more memory.

## Where to look

| Pages | Topic |
|---|---|
| 8-15 | Table of contents |
| 18-24 | Preface: intended readers, topics left out, code links |
| 26-45 | Python, NumPy and Matplotlib basics |
| 46-61 | Perceptrons and logic gates |
| 62-104 | Neural network forward pass, activation functions, MNIST inference |
| 106-144 | Loss functions, numerical gradients, first training loop |
| 146-186 | Backpropagation with computational graphs, layer code, gradient check |
| 188-201 | Optimizers: SGD, Momentum, AdaGrad, Adam, and their MNIST comparison |
| 201-213 | Weight initialization and Batch Normalization |
| 213-225 | Overfitting, weight decay, Dropout, hyperparameter search |
| 226-241 | CNN theory: convolution, padding, stride, pooling |
| 241-253 | CNN code with im2col and MNIST training |
| 254-258 | Filter visualization, LeNet and AlexNet |
| 260-267 | Deeper networks and why depth helps |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
