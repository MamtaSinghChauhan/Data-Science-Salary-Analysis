# 🔥 Fire and Smoke Detection System - Complete Setup Guide

## 📋 Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation Steps](#installation-steps)
3. [Configuration](#configuration)
4. [Running the Project](#running-the-project)
5. [Testing](#testing)
6. [Troubleshooting](#troubleshooting)
7. [Project Structure](#project-structure)

---

## 🎯 Prerequisites

Before starting, ensure you have:

- **Python 3.8 or higher** installed
- **Webcam** (for live detection) or test video/images
- **Gmail account** (for email notifications)
- **VSCode** installed
- **Git** (optional, for version control)

### Check Python Version
```bash
python --version
# or
python3 --version
```

---

## 📦 Installation Steps

### Step 1: Open Project in VSCode

1. Open VSCode
2. Click `File` → `Open Folder`
3. Navigate to your project directory (`/vercel/sandbox`)
4. Click `Select Folder`

### Step 2: Open Terminal in VSCode

- Press `` Ctrl + ` `` (backtick) or
- Click `Terminal` → `New Terminal` from the menu

### Step 3: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

### Step 4: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- `opencv-python` - Computer vision library
- `tensorflow` - Machine learning framework
- `keras` - Deep learning API
- `numpy` - Numerical computing
- `pygame` - For alarm sounds
- `python-dotenv` - Environment variable management
- `pillow` - Image processing

**Installation time:** 5-10 minutes depending on your internet speed.

---

## ⚙️ Configuration

### Step 1: Setup Email Notifications

1. **Copy the example environment file:**
```bash
cp .env.example .env
```

2. **Open `.env` file in VSCode** and configure:

```env
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password
RECEIVER_EMAIL=receiver_email@gmail.com
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

### Step 2: Generate Gmail App Password

⚠️ **Important:** Don't use your regular Gmail password!

1. Go to your Google Account: https://myaccount.google.com/
2. Click on `Security` (left sidebar)
3. Enable `2-Step Verification` (if not already enabled)
4. Search for "App passwords" or go to: https://myaccount.google.com/apppasswords
5. Select `Mail` and `Other (Custom name)`
6. Enter "Fire Detection System"
7. Click `Generate`
8. Copy the 16-character password
9. Paste it in `.env` as `SENDER_PASSWORD`

### Step 3: Create the ML Model

```bash
python model_trainer.py
```

This creates a model architecture. The model will be saved in `models/fire_smoke_model.h5`.

**Note:** For production use, you'll need to train this model with actual fire/smoke images. The system includes a color-based fallback detector that works without training.

---

## 🚀 Running the Project

### Option 1: Run Full Detection System

```bash
python detector.py
```

**What happens:**
- Opens your webcam
- Starts real-time detection
- Shows live video feed with detection overlay
- Triggers alarm when fire/smoke detected
- Sends email notification

**Controls:**
- Press `q` to quit
- Press `s` to save screenshot

### Option 2: Test Individual Components

```bash
python test_system.py
```

This tests:
- Configuration loading
- Alarm system
- Email connection
- Model loading

### Option 3: Test on Video/Image Files

```bash
# Test on video file
python video_test.py path/to/video.mp4

# Test on image file
python video_test.py path/to/image.jpg
```

---

## 🧪 Testing

### Test 1: System Components Test

```bash
python test_system.py
```

Expected output:
```
Testing Configuration...
✓ Confidence Threshold: 0.7
✓ Detection Cooldown: 30s
...
✅ ALL TESTS COMPLETED!
```

### Test 2: Alarm Test

The alarm will play automatically during the system test. You should hear beeping sounds.

### Test 3: Email Test

During `test_system.py`, you'll be prompted:
```
Do you want to send a test email? (y/n):
```

Type `y` and press Enter to send a test email.

### Test 4: Live Detection Test

1. Run the detector:
```bash
python detector.py
```

2. Show fire/smoke images to your webcam (from phone/tablet)
3. Or use a lighter/match (⚠️ **BE CAREFUL!**)
4. System should detect and trigger alarm + email

---

## 🔧 Troubleshooting

### Issue 1: "No module named 'cv2'"

**Solution:**
```bash
pip install opencv-python
```

### Issue 2: "Could not open video source"

**Possible causes:**
- Webcam not connected
- Webcam in use by another application
- Wrong camera index

**Solution:**
```bash
# Try different camera indices
# Edit detector.py and change camera_index in Config
# Or test with:
python -c "import cv2; cap = cv2.VideoCapture(0); print('Camera 0:', cap.isOpened())"
```

### Issue 3: Email not sending

**Check:**
1. ✓ 2-Step Verification enabled on Gmail
2. ✓ App Password generated (not regular password)
3. ✓ `.env` file exists and has correct credentials
4. ✓ No spaces in email/password in `.env`

**Test email connection:**
```bash
python test_system.py
```

### Issue 4: TensorFlow installation fails

**For older systems:**
```bash
pip install tensorflow==2.13.0
```

**For M1/M2 Mac:**
```bash
pip install tensorflow-macos
pip install tensorflow-metal
```

### Issue 5: Pygame/Alarm not working

**Solution:**
```bash
pip install --upgrade pygame
```

The system will still work with console alarm messages if pygame fails.

### Issue 6: Model not found

**Solution:**
```bash
python model_trainer.py
```

The system will use color-based detection as fallback if model is missing.

---

## 📁 Project Structure

```
fire-smoke-detection/
│
├── detector.py              # Main detection script
├── model_trainer.py         # ML model creation/training
├── email_notifier.py        # Email notification system
├── alarm_system.py          # Alarm/buzzer system
├── config.py                # Configuration management
├── test_system.py           # System testing script
├── video_test.py            # Video/image testing script
│
├── requirements.txt         # Python dependencies
├── .env.example            # Example environment variables
├── .env                    # Your configuration (create this)
│
├── models/                 # ML models directory
│   └── fire_smoke_model.h5
│
├── SETUP_GUIDE.md          # This file
└── README.md               # Project overview
```

---

## 🎓 How It Works

### 1. **Computer Vision (CV)**
- Captures video frames from webcam
- Preprocesses images (resize, normalize)
- Analyzes each frame for fire/smoke patterns

### 2. **Machine Learning (ML)**
- Uses MobileNetV2 (transfer learning)
- Trained to classify: Normal, Fire, Smoke
- Outputs confidence scores

### 3. **Color-Based Detection (Fallback)**
- Detects fire: Red-orange-yellow colors
- Detects smoke: Gray colors
- Works without trained model

### 4. **Alert System**
- **Alarm:** Plays beeping sound using pygame
- **Email:** Sends notification with screenshot
- **Cooldown:** Prevents spam (30 seconds default)

---

## 🎯 Next Steps

### For Better Accuracy:

1. **Collect Training Data:**
   - Gather fire images (500+)
   - Gather smoke images (500+)
   - Gather normal images (500+)

2. **Train the Model:**
   ```python
   from model_trainer import FireSmokeModelTrainer
   
   trainer = FireSmokeModelTrainer()
   # Load your dataset
   # trainer.train_model(train_data, val_data, epochs=20)
   trainer.save_model()
   ```

3. **Fine-tune Detection:**
   - Adjust `CONFIDENCE_THRESHOLD` in `.env`
   - Adjust `DETECTION_COOLDOWN` in `.env`

### For Production Deployment:

1. **Hardware Integration:**
   - Connect real buzzer/siren to GPIO pins
   - Use Raspberry Pi for dedicated system

2. **Multiple Cameras:**
   - Modify code to support multiple camera feeds
   - Add camera location tracking

3. **Cloud Integration:**
   - Upload alerts to cloud database
   - Create web dashboard for monitoring

---

## 📞 Support

If you encounter issues:

1. Check this guide's Troubleshooting section
2. Verify all dependencies are installed
3. Check Python version compatibility
4. Review error messages carefully

---

## 🔒 Security Notes

- ⚠️ Never commit `.env` file to Git
- ⚠️ Use App Passwords, not regular passwords
- ⚠️ Keep your credentials secure
- ⚠️ Review email permissions regularly

---

## ✅ Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created and configured
- [ ] Gmail App Password generated
- [ ] Model created (`python model_trainer.py`)
- [ ] System tested (`python test_system.py`)
- [ ] Webcam working
- [ ] Ready to run (`python detector.py`)

---

**🎉 You're all set! Run `python detector.py` to start detecting fire and smoke!**
