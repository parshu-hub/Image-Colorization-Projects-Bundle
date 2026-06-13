\# Time-Based Historical Image Colorization



\## Project Overview



Time-Based Historical Image Colorization is a Python-based desktop application that colorizes grayscale historical photographs according to the time period they represent. The system first predicts the possible era of the image and then applies a suitable historical color tone to generate an era-based colorized result.



The application also allows the user to manually change the era if the automatic prediction is not correct. This makes the project more flexible and useful for historical photograph restoration and visualization.



\## Main Idea



Traditional image colorization converts grayscale images into color images using deep learning. In this project, normal colorization is combined with time-based palette adjustment so that the output looks more suitable for a selected historical era.



For example:

\- 1900s images are shown with muted and faded tones

\- 1930s images use soft vintage tones

\- 1950s images use balanced warmer colors

\- 1970s images use slightly warm and faded retro tones



\## Features



\- Upload grayscale historical image

\- Automatic era prediction

\- Manual era selection

\- Deep learning based image colorization

\- Era-based historical palette adjustment

\- Display original and output images side by side

\- Save final output image

\- Easy-to-use GUI built using Tkinter



\## Technologies Used



\- Python

\- OpenCV

\- Tkinter

\- Pillow

\- NumPy

\- Pretrained Caffe colorization model



\## Project Modules



\### 1. `colorize\_model.py`

This file performs the base image colorization using the pretrained OpenCV deep learning model.



\### 2. `palette\_utils.py`

This file applies time-based color effects according to the selected era.



\### 3. `era\_classifier.py`

This file predicts the likely historical era of the uploaded grayscale image using simple image statistics.



\### 4. `gui\_app.py`

This file provides the graphical user interface for uploading images, selecting era, generating output, and saving results.



\## Folder Structure



```text

time-based-historical-colorization

├── models

│   ├── colorization\_deploy\_v2.prototxt

│   ├── colorization\_release\_v2.caffemodel

│   └── pts\_in\_hull.npy

├── input

├── output

├── palettes

├── gui\_app.py

├── colorize\_model.py

├── era\_classifier.py

├── palette\_utils.py

├── requirements.txt

└── README.md

