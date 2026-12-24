# Real-Time Image Filters

A Python project for applying different image filters to a live camera feed in real time.

## Overview

This project captures live video from a camera and applies a selected image filter to each frame in real time.

The project includes several filters for changing brightness, colors, contrast, grayscale, negative effects, and color quantization.

The filter is selected using the `filter_name` variable, allowing different effects to be tested easily.

## Requirements

- Python
- OpenCV
- NumPy
- Matplotlib
- Pillow

## Installation

Install the required libraries:

```bash
pip install opencv-python numpy matplotlib pillow
```

## Usage

Run the Python file:

```bash
python real-time-image-filters.py
```

The camera will open and the selected filter will be applied to the live video.

To change the filter, modify:

```python
filter_name = "quantize_image"
```

For example:

```python
filter_name = "Vintage"
```

Press `q` to exit the program.

## Features

- Real-time camera processing
- Multiple image filters
- Brightness adjustment
- Grayscale conversion
- Color effects
- Negative effect
- Color quantization
- Easy filter selection
- OpenCV and NumPy-based image processing
