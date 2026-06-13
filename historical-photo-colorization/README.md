\# Colorization of Historical Photographs



\## Project Overview



Colorization of Historical Photographs is a Python-based image colorization project designed to restore grayscale historical images with color tones that better match specific historical periods. The project focuses on two example periods: the 1920s and World War II (WW2).



Instead of applying a single generic colorization output to all historical photos, this project refines the generated image according to the selected time period. This makes the output more historically informed and visually suitable for the chosen era.



\## Problem Statement



Automatic image colorization generates a plausible color version of a grayscale image, but historical photographs require more than general colorization. Different time periods had different clothing, architecture, military equipment, film reproduction characteristics, and visual tone. Because grayscale images do not contain true original color information, historical colorization must rely on informed assumptions and reference materials.



The aim of this project is to colorize historical grayscale photographs while introducing period-specific refinement for improved historical plausibility.



\## Objective



\- To colorize grayscale historical photographs using deep learning

\- To refine the output according to selected historical periods

\- To compare historical period outputs such as 1920s and WW2

\- To create a simple and reproducible Python project

\- To support historically informed image restoration experiments



\## Historical Periods Covered



\### 1. 1920s

The 1920s output is adjusted to produce a slightly warm and soft historical appearance.



\### 2. WW2

The WW2 output is refined with more muted and restrained tones to better reflect the visual character often associated with wartime archival imagery.



\## Features



\- Input grayscale historical photograph

\- Base colorization using pretrained OpenCV deep learning model

\- Period-specific palette refinement

\- Support for 1920s and WW2 outputs

\- Easy output generation and saving

\- Reproducible Python implementation



\## Technologies Used



\- Python

\- OpenCV

\- NumPy

\- Pillow

\- Matplotlib

\- Pretrained Caffe colorization model



\## Dataset Description



This project uses a small curated historical reference dataset grouped by historical period. Reference images are stored separately for the 1920s and WW2. These images are used to guide historical palette decisions and improve period-specific refinement logic.



Suggested dataset structure:



```text

dataset

├── 1920s

└── ww2

