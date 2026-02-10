# 🥔 Potato Counter using YOLOv8

A computer vision system that detects and **accurately counts unique potatoes in videos** using YOLOv8 and object tracking.  
Each potato is counted **only once**, even if it disappears from the frame.

---

## ✨ Key Highlights
- YOLOv8-based object detection
- BoT-SORT tracking for unique potato counting
- Prevents double counting across frames
- Video inference with total count
- Output video saved at original FPS

---

## 🧠 Problem Statement
Frame-wise object detection causes fluctuating counts when objects leave the frame.  
This project solves the issue using **persistent object tracking**, ensuring each potato is counted exactly once throughout the video.

---

## 🛠 Tech Stack
- Python
- YOLOv8 (Ultralytics)
- OpenCV
- BoT-SORT Tracker
- NumPy

---

## 📁 Project Structure


potato-counter/
├── video_infer.py
├── infer.py
├── best.pt
├── requirements.txt
├── test_images/
├── test_videos/

---

## ⚙️ Installation
```bash
pip install -r requirements.txt


▶️ Run Video Inference
python video_infer.py

Output:
output_normal_speed.mp4
Final total potato count printed in terminal

🔍 How It Works
YOLOv8 detects potatoes in each video frame
BoT-SORT assigns a unique ID to each potato
IDs persist across frames
Each potato is counted only once
Final output gives the total potato count in the video




📊 Results
Accurate total potato count
Robust to occlusion and object disappearance
No duplicate counting


🚀 Future Improvements
Line-crossing based counting
Streamlit web application
Webcam support
CSV export of analytics



⚠️ Notes
Real-time playback depends on hardware performance
Output video is saved at original FPS for smooth viewing



👨‍💻 Author
Azam Ansari


