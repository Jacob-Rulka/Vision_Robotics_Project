# Crazy Taxi Driver: YOLO Object Detection on GoPiGo

## Overview

This project implements a custom YOLO object detection model on a GoPiGo robot using a Raspberry Pi and ROS2. The robot captures camera footage and identifies humans, busses, and semis in real time.

## Repository Structure

* `dataset/` - Dataset configuration (`data.yaml`)
* `models/` - Trained YOLO weights (`best.pt`)
* `ros2_ws/` - ROS2 package containing the camera publisher and YOLO subscriber nodes
* `results/` - Training graphs, confusion matrices, and validation outputs

## Project Steps & Results

### 1. YOLO Model Training

* Segmented and labeled training footage (strictly before the 40-minute mark) into three classes:
* Split data into Train (`[X%]`), Validation (`[X%]`), and Test (`[X%]`) sets.
* Trained the model using Ultralytics YOLO for 50 epochs.

**Training & Evaluation Graphs:**

![Training Results](media/results.png)

![Normalized Confusion Matrix](media/confusion_matrix_normalized.png)

![Validation Predictions](media/val_batch2_pred.jpg)

### 2. Hardware & Setup

* Assembled the GoPiGo robot and connected the Raspberry Pi and camera module.
* Installed Ubuntu, ROS2, GoPiGo libraries, and Ultralytics on the Raspberry Pi.
* Transferred the trained weights (`best.pt`) to the Raspberry Pi.

### 3. ROS2 Implementation

* **Publisher Node (`camera_publisher.py`):** Reads frames from the Raspberry Pi camera and publishes them to a ROS2 image topic.
* **Subscriber Node (`yolo_subscriber.py`):** Subscribes to the image topic, runs YOLO inference on each frame, and saves the annotated output locally.

### 4. Inference & Demo Results

* Successfully ran inference on test images and live camera footage on the Raspberry Pi.

## Problems
Raspberry Pi Hardware Failure: During final deployment and live testing, the Raspberry Pi completely stopped working. Because of this hardware failure, we were unable to properly test the full system on the physical GoPiGo robot or capture live on-device inference footage. All software components, ROS2 nodes, and trained model weights were completed and verified prior to the failure. We implemented our code using a webcam directly connected to our computer rather than the GoPiGo.

## Contributors

* Instructor access granted to `chandima-ccsu`
