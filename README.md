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
  * `human`: 4,135 instances
  * `bus`: 115 instances
  * `semi`: 49 instances
* Split data into Train (`[X%]`), Validation (`[X%]`), and Test (`[X%]`) sets.
* Trained the model using Ultralytics YOLO for 50 epochs.

**Training Metrics (at Epoch 50):**

* **mAP@50:** ~0.90
* **mAP@50-95:** ~0.48
* **Precision:** ~0.86
* **Recall:** ~0.86

**Training & Evaluation Graphs:**

![Training Results](results/results.png)

![Normalized Confusion Matrix](results/confusion_matrix_normalized.png)

![Validation Predictions](results/val_batch2_pred.jpg)

### 2. Hardware & Setup

* Assembled the GoPiGo robot and connected the Raspberry Pi and camera module.
* Installed Ubuntu, ROS2, GoPiGo libraries, and Ultralytics on the Raspberry Pi.
* Transferred the trained weights (`best.pt`) to the Raspberry Pi.

### 3. ROS2 Implementation

* **Publisher Node (`camera_publisher.py`):** Reads frames from the Raspberry Pi camera and publishes them to a ROS2 image topic.
* **Subscriber Node (`yolo_subscriber.py`):** Subscribes to the image topic, runs YOLO inference on each frame, and saves the annotated output locally.

### 4. Inference & Demo Results

* Successfully ran inference on test images and live camera footage on the Raspberry Pi.
* **Demo Video Link:** `[Insert Link]`

## How to Run

1. Build and source the ROS2 workspace:

```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
```

2. Run the camera publisher node:

```bash
ros2 run crazy_taxi_pkg camera_publisher
```

3. In a new terminal, run the YOLO inference subscriber node:

```bash
ros2 run crazy_taxi_pkg yolo_subscriber
```

## Contributors

* `[Your Name]` (`[GitHub Username]`)
* Instructor access granted to `chandima-ccsu`
