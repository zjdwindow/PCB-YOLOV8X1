# PCB-YOLOV8X

A network for detecting micro-sized defects on PCB surfaces based on enhanced feature information.

## Overview

This repository contains the implementation of **PCB-YOLOV8X**, an improved YOLOv8-based model for PCB surface micro-defect detection. The model introduces three key enhancements to address challenges in detecting tiny defects (open circuits, spurious copper, mouse bites, missing holes, short circuits, and spurs).

## Key Features

- **C2f-DCNV2 Module**: Adaptive feature extraction using deformable convolution (DCNv2) to handle irregular defect geometries
- **SPPF-LSKA Module**: Efficient feature enhancement with Large-Separable-Kernel Attention for long-range dependencies
- **IWD-CIoU Loss**: Improved bounding box regression using Gaussian Wasserstein distance for micro-defect localization



## Requirements

- Python 3.8+
- PyTorch 2.0.1+
- CUDA 11.0+ (recommended)

## Dataset

Download the PCB defect dataset from [Beijing Intelligent Robotics Open Laboratory](https://robotics.pkusz.edu.cn/resources/dataset/).

## Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/PCB-YOLOV8X.git  
cd PCB-YOLOV8X

# Install dependencies
pip install -r requirements.txt

# Train
python mytrain.py model=ultralytics/cfg/models/v8/yolov8-pcb.yaml data=datasets/pcb/mydata.yaml epochs=300 batch=16

# Predict
python mypre.py weights=best.pt source=./test_images
