\# Cross-Domain Image Colorization



\## Project Overview



Cross-Domain Image Colorization is a Python-based desktop application that colorizes images from multiple domains using domain-specific methods. Instead of applying one single algorithm to every type of image, the project selects a suitable colorization technique based on the type of input image.



The application supports multiple domains such as black-and-white photographs, grayscale sketches, and infrared or satellite images. A graphical user interface allows the user to upload an image, choose the appropriate domain, preview the generated output, and save the final result.



\## Problem Statement



Image colorization is the process of generating a color image from a grayscale or non-natural image. Different domains require different colorization approaches. For example, a black-and-white photograph should be restored with realistic colors, while an infrared or satellite image often requires false-color mapping to make hidden information visually interpretable.



The aim of this project is to build a cross-domain colorization system that can handle multiple input types through an easy-to-use GUI.



\## Objective



\- To build a GUI-based image colorization system

\- To support multiple image domains using domain-aware algorithms

\- To colorize black-and-white photos using deep learning

\- To colorize sketches using artistic rule-based enhancement

\- To convert infrared/satellite grayscale images into visually interpretable false-color outputs

\- To allow users to preview and save results



\## Supported Domains



\### 1. Black-and-White Photo

This domain uses OpenCV’s pretrained deep-learning colorization model to generate realistic color outputs from grayscale photographs.



\### 2. Sketch

This domain uses rule-based stylized coloring by blending grayscale sketches with generated color overlays to produce an artistic colorized output.



\### 3. Infrared / Satellite

This domain uses false-color mapping to convert grayscale infrared or satellite-like images into colored outputs that improve visual interpretation.



\## Features



\- Upload input image

\- Select image domain from dropdown menu

\- Domain-specific colorization

\- Preview original image and output image side by side

\- Save generated output image

\- Simple desktop GUI using Tkinter

\- Suitable for multiple input image categories



\## Technologies Used



\- Python

\- OpenCV

\- Tkinter

\- Pillow

\- NumPy

\- Matplotlib

\- Pretrained Caffe colorization model



\## Methodology



The project uses different methods for different domains:



\- \*\*Black-and-White Photos:\*\* A pretrained OpenCV deep neural network colorization model is used. The grayscale image is processed in Lab color space, where the model predicts the missing color channels.

\- \*\*Sketch Images:\*\* A rule-based color overlay method is used to create an artistic colorized version of the sketch.

\- \*\*Infrared/Satellite Images:\*\* A false-color mapping method is used to transform grayscale intensity values into visually meaningful color patterns.



This domain-aware approach makes the system adaptable and practical for handling more than one type of input image.



\## Folder Structure



```text

cross-domain-image-colorization

├── models

│   ├── colorization\_deploy\_v2.prototxt

│   ├── colorization\_release\_v2.caffemodel

│   └── pts\_in\_hull.npy

├── input

├── output

├── gui\_app.py

├── colorize\_model.py

├── domain\_utils.py

├── requirements.txt

└── README.md

