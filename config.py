import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for Fire and Smoke Detection System"""
    
    # Email Settings
    SENDER_EMAIL = os.getenv('SENDER_EMAIL', '')
    SENDER_PASSWORD = os.getenv('SENDER_PASSWORD', '')
    RECEIVER_EMAIL = os.getenv('RECEIVER_EMAIL', '')
    SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
    
    # Detection Settings
    CONFIDENCE_THRESHOLD = float(os.getenv('CONFIDENCE_THRESHOLD', 0.7))
    DETECTION_COOLDOWN = int(os.getenv('DETECTION_COOLDOWN', 30))  # seconds
    
    # Camera Settings
    CAMERA_INDEX = 0
    FRAME_WIDTH = 640
    FRAME_HEIGHT = 480
    
    # Model Settings
    MODEL_PATH = 'models/fire_smoke_model.h5'
    IMG_SIZE = (224, 224)
    
    # Alarm Settings
    ALARM_SOUND_PATH = 'sounds/alarm.wav'
    ALARM_DURATION = 5  # seconds
    
    @staticmethod
    def validate():
        """Validate configuration"""
        if not Config.SENDER_EMAIL or not Config.SENDER_PASSWORD:
            print("WARNING: Email credentials not configured. Email notifications will be disabled.")
            return False
        return True
