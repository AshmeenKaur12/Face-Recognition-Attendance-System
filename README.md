# Face-Recognition-Attendance-System

A real-time face recognition system to automate attendance marking using Python and OpenCV.

---

## 🧠 Overview

This project captures faces from the webcam, recognizes them using trained face encodings, and automatically logs attendance into a CSV file with timestamps.  
It eliminates manual attendance marking and improves efficiency.

---

## 📦 Features

- 📷 Real-time face detection
- 🧠 Face recognition using encodings
- 📝 Automatic attendance logging (CSV)
- 👤 Multiple face support
- ⏱️ Timestamped attendance records
- 💻 Simple and easy-to-understand Python implementation

---

## 🛠️ Technologies Used

- Python 3.x
- OpenCV
- face_recognition library
- NumPy
- Pandas
- CSV file handling

---

## 📁 Project Structure

```
Face-Recognition-Attendance-System/
│
├── dataset/                 # Folder containing images of known persons
│   ├── person1.jpg
│   ├── person2.jpg
│
├── attendance.csv           # Generated attendance file
├── main.py                  # Main program file
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/AshmeenKaur12/Face-Recognition-Attendance-System.git
cd Face-Recognition-Attendance-System
```

### 2️⃣ Install Required Libraries

```bash
pip install opencv-python
pip install face_recognition
pip install numpy
pip install pandas
```

Or install using requirements file:

```bash
pip install -r requirements.txt
```

---

## 🧠 How the System Works

1. Store known face images inside the `dataset/` folder.
2. The program encodes each face.
3. Webcam starts capturing live video.
4. Detected faces are compared with known encodings.
5. If matched:
   - Name is displayed on screen
   - Attendance is recorded in `attendance.csv`
   - Date and time are saved automatically

---

## ▶️ How to Run the Project

```bash
python main.py
```

Press **Q** to exit the webcam window.

---

## 📊 Sample Output (attendance.csv)

```
Name,Date,Time
Alice,2026-02-22,10:15:32
Bob,2026-02-22,10:16:10
```

---

## ⚠️ Important Notes

- Ensure good lighting for accurate recognition.
- Images inside `dataset/` should clearly show the face.
- File names of images will be used as the person's name.
- Works best with frontal face images.

---

## 🔮 Future Improvements

- Database integration (MySQL / MongoDB)
- GUI interface
- Email notification system
- Cloud-based deployment
- Mask detection integration

---

## 👩‍💻 Author

Ashmeen Kaur

GitHub: https://github.com/AshmeenKaur12

---

## 📜 License

This project is open-source and available under the MIT License.
