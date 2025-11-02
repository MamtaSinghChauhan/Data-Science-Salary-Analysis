"""
Test script for Fire and Smoke Detection System
Tests individual components without running the full detection
"""

import sys
from config import Config
from email_notifier import EmailNotifier
from alarm_system import AlarmSystem

def test_configuration():
    """Test configuration loading"""
    print("\n" + "="*60)
    print("Testing Configuration...")
    print("="*60)
    
    print(f"✓ Confidence Threshold: {Config.CONFIDENCE_THRESHOLD}")
    print(f"✓ Detection Cooldown: {Config.DETECTION_COOLDOWN}s")
    print(f"✓ Camera Index: {Config.CAMERA_INDEX}")
    print(f"✓ Frame Size: {Config.FRAME_WIDTH}x{Config.FRAME_HEIGHT}")
    
    if Config.SENDER_EMAIL:
        print(f"✓ Email configured: {Config.SENDER_EMAIL}")
    else:
        print("⚠ Email not configured")
    
    print("\n✅ Configuration test passed!")

def test_alarm():
    """Test alarm system"""
    print("\n" + "="*60)
    print("Testing Alarm System...")
    print("="*60)
    
    alarm = AlarmSystem()
    print("Playing test alarm for 2 seconds...")
    alarm.test_alarm()
    
    print("✅ Alarm test completed!")

def test_email():
    """Test email notification"""
    print("\n" + "="*60)
    print("Testing Email System...")
    print("="*60)
    
    notifier = EmailNotifier()
    
    if not notifier.enabled:
        print("⚠ Email not configured. Skipping email test.")
        print("To enable email notifications:")
        print("1. Copy .env.example to .env")
        print("2. Fill in your email credentials")
        return
    
    print("Testing email connection...")
    if notifier.test_connection():
        print("✅ Email connection successful!")
        
        response = input("\nDo you want to send a test email? (y/n): ")
        if response.lower() == 'y':
            notifier.send_alert('fire', None, 0.95)
    else:
        print("❌ Email connection failed!")

def test_model():
    """Test model loading"""
    print("\n" + "="*60)
    print("Testing Model...")
    print("="*60)
    
    import os
    from tensorflow import keras
    
    if os.path.exists(Config.MODEL_PATH):
        try:
            model = keras.models.load_model(Config.MODEL_PATH)
            print(f"✅ Model loaded successfully from {Config.MODEL_PATH}")
            print(f"Model input shape: {model.input_shape}")
            print(f"Model output shape: {model.output_shape}")
        except Exception as e:
            print(f"❌ Error loading model: {e}")
    else:
        print(f"⚠ Model not found at {Config.MODEL_PATH}")
        print("Run 'python model_trainer.py' to create the model")

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("🔥 FIRE AND SMOKE DETECTION SYSTEM - TEST SUITE")
    print("="*60)
    
    try:
        test_configuration()
        test_alarm()
        test_email()
        test_model()
        
        print("\n" + "="*60)
        print("✅ ALL TESTS COMPLETED!")
        print("="*60)
        print("\nNext steps:")
        print("1. Configure email in .env file (if not done)")
        print("2. Run 'python model_trainer.py' to create model")
        print("3. Run 'python detector.py' to start detection")
        
    except KeyboardInterrupt:
        print("\n\n👋 Tests interrupted by user")
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
