\# Context Aware Colorization of Complex Scenes



This project is a Python-based GUI application that colorizes grayscale images of complex scenes such as cityscapes, forests, and natural environments using a pretrained deep learning model in OpenCV.



\## Project Description



The application takes a grayscale image as input, processes it using a pretrained colorization model, and generates a colorized output image. The GUI allows the user to upload an image, generate the colorized result, save the output, and exit the application.



\## Features



\- Upload grayscale image

\- Generate colorized output automatically

\- Display original and colorized images side by side

\- Save colorized output image

\- Simple GUI interface

\- Suitable for complex scenes like cityscapes and landscapes



\## Technologies Used



\- Python

\- OpenCV

\- Tkinter

\- Pillow

\- NumPy

\- Pretrained Caffe colorization model



\## Folder Structure



```text

context-aware-colorization

├── models

│   ├── colorization\_deploy\_v2.prototxt

│   ├── colorization\_release\_v2.caffemodel

│   └── pts\_in\_hull.npy

├── input

├── output

├── gui\_app.py

├── colorize\_model.py

├── requirements.txt

└── README.md

