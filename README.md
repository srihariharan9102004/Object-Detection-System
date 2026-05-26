# 🤖 AI Object Detection & Tracking System

An advanced real-time **AI-powered Object Detection & Tracking System** developed using **YOLOv8**, **OpenCV**, and **PyTorch**.

The system detects and tracks multiple objects live through a webcam feed with high-speed inference, GPU acceleration, fullscreen visualization, FPS monitoring, and intelligent object tracking.

Designed for real-time computer vision applications such as:

- Smart Surveillance
- AI Security Systems
- Traffic Monitoring
- Smart Cities
- Industrial Automation
- Human/Object Tracking Systems

---

#  Features

-  Real-time object detection using YOLOv8
-  Multi-object tracking with ByteTrack
-  GPU acceleration using CUDA
-  Live webcam object tracking
-  FPS performance monitoring
-  Fullscreen AI dashboard interface
-  Object counting system
-  Smooth real-time bounding box rendering
-  High detection accuracy with confidence filtering
-  Lightweight and optimized for real-time performance

---

# 🛠️ Technologies Used

##  AI / Deep Learning
- YOLOv8 (Ultralytics)
- PyTorch
- ByteTrack Tracking Algorithm

## 💻 Computer Vision
- OpenCV

##  Hardware Acceleration
- CUDA GPU Support

##  Programming Language
- Python

---

#  System Capabilities

The AI system can detect and track:

- Persons
- Cars
- Bikes
- Buses
- Trucks
- Mobile Phones
- Bottles
- Chairs
- Animals
- Electronic Devices
- Multiple real-world objects simultaneously

---

# 📂 Project Structure

```bash
Object-Detection-System/
│
├── main.py
├── yolov8n.pt
├── yolov8s.pt
├── yolov8m.pt
└── README.md
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/srihariharan9102004/HorizonTechX_Object-Detection-System.git
```

---

## 2️⃣ Open Project Folder

```bash
cd Object-Detection-System
```

---

## 3️⃣ Install Required Libraries

```bash
pip install ultralytics opencv-python torch torchvision torchaudio
```

---

# ▶️ Run the Project

```bash
python main.py
```

---

#  GPU Acceleration (CUDA)

The project automatically detects GPU availability using PyTorch.

```python
if torch.cuda.is_available():
    model.to("cuda")
```

If CUDA is available:

- Faster inference speed
- Better real-time performance
- Stable object tracking
- Improved AI processing

---

#  How the System Works

## 1️⃣ Webcam Captures Live Video
The webcam continuously captures frames in real time.

## 2️⃣ YOLOv8 Detects Objects
YOLOv8 analyzes each frame and identifies objects.

## 3️⃣ ByteTrack Tracks Objects
The tracking algorithm assigns IDs and tracks object movement.

## 4️⃣ OpenCV Renders Results
Bounding boxes, labels, FPS, and object counts are displayed live.

## 5️⃣ GPU Accelerates Inference
CUDA improves processing speed for smoother detection.

---

#  Real-Time Dashboard Features

-  FPS Counter
-  Object Count Display
-  AI Detection Labels
-  Bounding Boxes
-  Fullscreen Monitoring Mode
-  Real-time Tracking IDs

---

# 🎯 Detection Optimization

The project improves accuracy using:

```python
conf=0.6
```

This reduces false detections and increases prediction confidence.

---

#  UI Highlights

- Fullscreen AI Monitoring Interface
- Smooth Bounding Box Visualization
- Real-time FPS Updates
- Clean Overlay Dashboard
- Modern Computer Vision Display

---

#  Future Enhancements

- Face Recognition Integration
- Vehicle Number Plate Detection
- AI Crowd Analysis
- Custom YOLO Model Training
- Gesture Recognition
- Smart Security Alert System
- Edge AI Deployment
- Video File Detection Support
- Cloud AI Monitoring Dashboard

---

# 👨‍💻 Author

## Srihariharan R

AI & Full Stack Developer  
Passionate about Artificial Intelligence, Computer Vision, Deep Learning, and Real-Time AI Systems.

---

#  Project Goal

The primary goal of this project is to build a real-time AI-powered object detection and tracking system capable of identifying and monitoring multiple objects efficiently using modern computer vision and deep learning technologies.