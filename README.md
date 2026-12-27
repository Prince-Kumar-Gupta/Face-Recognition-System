# Face Recognition System Using Python, OpenCV and MediaPipe

## Project Overview

This project focuses on developing a computer vision-based Face Recognition System using Python, OpenCV and MediaPipe.

The system processes visual input from a camera, detects human faces and uses facial information to identify or match individuals.

The project combines computer vision techniques and facial landmark analysis to explore real-time face processing and automated identification.

## Technologies Used

- **Python:** Core programming language.
- **OpenCV:** Image processing, camera access and computer vision operations.
- **MediaPipe:** Face detection and facial landmark extraction.
- **NumPy:** Numerical operations and array processing.

## Key Features

- Real-time camera input and image processing.
- Face detection using computer vision.
- Facial landmark detection using MediaPipe.
- Face recognition and identity matching.
- multiple-person recognition

## Working Principle

The system follows these general processing stages:

1. **Video Acquisition:** Captures real-time video frames through the camera using OpenCV.
2. **Face Detection:** Identifies faces present in the captured frames.
3. **Facial Landmark Detection:** Uses MediaPipe to extract important facial landmarks and facial information.
4. **Feature Processing:** Processes facial information to generate or obtain features for comparison.
5. **Face Recognition:** Compares the extracted facial features with previously registered information to identify a person.
6. **Output:** Displays the recognition result through the application interface.

*Note: The actual feature extraction and matching method depends on the recognition algorithm implemented in the project.*

## Project Structure

```text
Face-Recognition-System/
│
├── main.py
├── face_detection.py
├── face_recognition.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── assets/
    ├── project_demo.png
    └── project_working.mp4
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Face-Recognition-System.git
```

### 2. Navigate to the project directory

```bash
cd Face-Recognition-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

## Applications

- Automated attendance systems.
- Access control and authentication.
- Smart surveillance applications.
- Computer vision-based identification.
- Human-computer interaction.

These are potential applications, not necessarily features implemented in this project.

## Learning Outcomes

Through this project, I explored:

- Real-time image processing using OpenCV.
- Facial landmark detection using MediaPipe.
- Integration of multiple Python libraries.
- Camera handling and video-frame processing.
- Facial feature processing and identity matching.
- Structuring and developing a computer vision application.

## Future Improvements

- Improve recognition accuracy under different lighting conditions.
- Develop a more efficient facial feature matching algorithm.
- Integrate a cloud-based database.
- Deploy the system on an independent server.
- Explore edge deployment and embedded computer vision.

## Author

**Prince Kumar Gupta**

Mechanical Engineering Student  
National Institute of Technology, Jamshedpur

## Acknowledgements

Thanks to the developers and communities behind Python, OpenCV and MediaPipe for providing tools and resources that made this project possible.

---

If you find this project interesting, feel free to explore the repository and share your feedback!
