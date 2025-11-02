# 🔥 Fire and Smoke Detection System

## Real-time Fire and Smoke Detection using Computer Vision and Machine Learning

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-green.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 🎯 Overview

An intelligent fire and smoke detection system that uses computer vision and machine learning to detect fire and smoke in real-time from webcam feeds or video files. When detection occurs, the system:

- 🚨 **Triggers an alarm** (audio buzzer)
- 📧 **Sends email notifications** with screenshots
- 📊 **Displays confidence scores** in real-time
- 💾 **Saves detection logs** and screenshots

---

## ✨ Features

### Core Features
- ✅ Real-time fire and smoke detection
- ✅ Machine Learning model (MobileNetV2 transfer learning)
- ✅ Color-based detection fallback
- ✅ Audio alarm system
- ✅ Email notifications with images
- ✅ Confidence scoring
- ✅ Detection cooldown to prevent spam
- ✅ Screenshot capture
- ✅ Support for webcam, video files, and images

### Technical Features
- 🧠 Deep Learning with TensorFlow/Keras
- 👁️ Computer Vision with OpenCV
- 🎵 Audio alerts with Pygame
- 📧 SMTP email integration
- ⚙️ Configurable settings via .env
- 🔄 Automatic fallback detection
- 📸 Frame-by-frame analysis

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.8+ |
| **Computer Vision** | OpenCV |
| **Machine Learning** | TensorFlow, Keras |
| **Deep Learning Model** | MobileNetV2 (Transfer Learning) |
| **Audio** | Pygame |
| **Email** | SMTP (smtplib) |
| **Configuration** | python-dotenv |
| **Image Processing** | Pillow, NumPy |

---

## 📋 Prerequisites

- Python 3.8 or higher
- Webcam (for live detection)
- Gmail account (for email notifications)
- 2GB+ RAM
- Internet connection (for initial setup)

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Email

```bash
cp .env.example .env
# Edit .env with your email credentials
```

### 3. Create Model

```bash
python model_trainer.py
```

### 4. Run Detection

```bash
python detector.py
```

**For detailed setup instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)**

---

## 📖 Usage

### Basic Usage

```bash
# Run with webcam
python detector.py

# Test system components
python test_system.py

# Test on video file
python video_test.py video.mp4

# Test on image
python video_test.py image.jpg
```

### Controls

| Key | Action |
|-----|--------|
| `q` | Quit detection |
| `s` | Save screenshot |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Video Input                          │
│              (Webcam / Video File)                      │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Frame Preprocessing                        │
│         (Resize, Normalize, Color Convert)              │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                Detection Engine                         │
│  ┌──────────────────┐    ┌──────────────────┐          │
│  │   ML Model       │    │  Color-Based     │          │
│  │  (MobileNetV2)   │ OR │   Detection      │          │
│  └──────────────────┘    └──────────────────┘          │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│            Detection Result                             │
│     (Type: Fire/Smoke/Normal, Confidence)               │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Alert System                               │
│  ┌──────────────────┐    ┌──────────────────┐          │
│  │  Audio Alarm     │    │  Email           │          │
│  │  (Pygame)        │    │  Notification    │          │
│  └──────────────────┘    └──────────────────┘          │
└─────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
fire-smoke-detection/
│
├── 🎯 Core Files
│   ├── detector.py              # Main detection script
│   ├── model_trainer.py         # ML model creation
│   ├── email_notifier.py        # Email system
│   ├── alarm_system.py          # Alarm system
│   └── config.py                # Configuration
│
├── 🧪 Testing
│   ├── test_system.py           # Component tests
│   └── video_test.py            # Video/image tests
│
├── ⚙️ Configuration
│   ├── requirements.txt         # Dependencies
│   ├── .env.example            # Config template
│   └── .env                    # Your config
│
├── 📚 Documentation
│   ├── README.md               # This file
│   └── SETUP_GUIDE.md          # Detailed setup
│
└── 📦 Generated
    └── models/                 # ML models
        └── fire_smoke_model.h5
```

---

## 🔧 Configuration

Edit `.env` file:

```env
# Email Settings
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password
RECEIVER_EMAIL=receiver@email.com

# Detection Settings
CONFIDENCE_THRESHOLD=0.7        # 0.0 to 1.0
DETECTION_COOLDOWN=30           # seconds

# Camera Settings (in config.py)
CAMERA_INDEX=0                  # 0 for default webcam
FRAME_WIDTH=640
FRAME_HEIGHT=480
```

---

## 🧠 How It Works

### 1. Detection Methods

#### A. Machine Learning Detection
- Uses MobileNetV2 pre-trained on ImageNet
- Transfer learning for fire/smoke classification
- 3 classes: Normal, Fire, Smoke
- Confidence threshold: 70% (configurable)

#### B. Color-Based Detection (Fallback)
- **Fire Detection:** Red-orange-yellow color ranges in HSV
- **Smoke Detection:** Gray color ranges in HSV
- Percentage-based threshold
- Works without trained model

### 2. Alert System

#### Alarm
- Generates beep sound using pygame
- Plays for 5 seconds (configurable)
- Runs in separate thread (non-blocking)

#### Email Notification
- Sends HTML formatted email
- Includes detection screenshot
- Shows confidence score and timestamp
- Uses Gmail SMTP with App Password

### 3. Detection Flow

```python
1. Capture frame from camera
2. Preprocess frame (resize, normalize)
3. Run detection (ML or color-based)
4. Check confidence threshold
5. If detected:
   - Trigger alarm
   - Send email
   - Apply cooldown
6. Display annotated frame
7. Repeat
```

---

## 📊 Performance

| Metric | Value |
|--------|-------|
| **FPS** | 15-30 (depends on hardware) |
| **Detection Latency** | < 100ms |
| **False Positive Rate** | Low (with trained model) |
| **Email Send Time** | 2-5 seconds |
| **Alarm Response** | Immediate |

---

## 🎓 Training Your Own Model

### Step 1: Prepare Dataset

```
dataset/
├── train/
│   ├── normal/     # 500+ images
│   ├── fire/       # 500+ images
│   └── smoke/      # 500+ images
└── validation/
    ├── normal/     # 100+ images
    ├── fire/       # 100+ images
    └── smoke/      # 100+ images
```

### Step 2: Train Model

```python
from model_trainer import FireSmokeModelTrainer
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# Create data generators
train_datagen = ImageDataGenerator(rescaling=1./255)
train_data = train_datagen.flow_from_directory(
    'dataset/train',
    target_size=(224, 224),
    batch_size=32,
    class_mode='categorical'
)

val_data = train_datagen.flow_from_directory(
    'dataset/validation',
    target_size=(224, 224),
    batch_size=32,
    class_mode='categorical'
)

# Train
trainer = FireSmokeModelTrainer()
trainer.create_model()
trainer.train_model(train_data, val_data, epochs=20)
trainer.save_model()
```

---

## 🔍 Testing

### Unit Tests

```bash
# Test all components
python test_system.py
```

### Integration Tests

```bash
# Test with video
python video_test.py test_video.mp4

# Test with image
python video_test.py test_image.jpg
```

### Live Testing

```bash
# Test with webcam
python detector.py
```

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| **Camera not opening** | Check camera index, close other apps using camera |
| **Email not sending** | Verify Gmail App Password, check .env file |
| **Model not found** | Run `python model_trainer.py` |
| **Low FPS** | Reduce frame size in config.py |
| **False detections** | Increase CONFIDENCE_THRESHOLD in .env |
| **No alarm sound** | Check pygame installation, volume settings |

**For detailed troubleshooting, see [SETUP_GUIDE.md](SETUP_GUIDE.md)**

---

## 🚀 Future Enhancements

- [ ] Multi-camera support
- [ ] Cloud storage integration
- [ ] Mobile app notifications
- [ ] Web dashboard
- [ ] Raspberry Pi GPIO buzzer support
- [ ] SMS notifications
- [ ] Database logging
- [ ] Real-time streaming to web
- [ ] Advanced analytics
- [ ] Custom model training UI

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Created with ❤️ for safety and security

---

## 🙏 Acknowledgments

- TensorFlow team for the amazing ML framework
- OpenCV community for computer vision tools
- MobileNetV2 architecture by Google
- Python community for excellent libraries

---

## 📞 Support

For issues and questions:
- Check [SETUP_GUIDE.md](SETUP_GUIDE.md)
- Review troubleshooting section
- Test with `test_system.py`

---

## ⚠️ Disclaimer

This system is designed for educational and demonstration purposes. For critical safety applications, please use certified fire detection systems and consult with fire safety professionals.

---

## 🎯 Use Cases

- 🏠 Home safety monitoring
- 🏢 Office fire detection
- 🏭 Industrial safety
- 🔬 Laboratory monitoring
- 🎓 Educational projects
- 🔧 IoT integration projects
- 🤖 Robotics applications

---

**🔥 Stay Safe! Detect Early! 🔥**
