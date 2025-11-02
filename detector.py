import cv2
import numpy as np
import tensorflow as tf
from tensorflow import keras
import time
from datetime import datetime
from email_notifier import EmailNotifier
from alarm_system import AlarmSystem
from config import Config

class FireSmokeDetector:
    """
    Real-time fire and smoke detection system using computer vision and ML
    """
    
    def __init__(self, model_path=None):
        """Initialize detector with model and notification systems"""
        
        # Load model
        if model_path is None:
            model_path = Config.MODEL_PATH
        
        try:
            self.model = keras.models.load_model(model_path)
            print("✅ Model loaded successfully!")
        except Exception as e:
            print(f"⚠️ Could not load model: {e}")
            print("Using color-based detection as fallback...")
            self.model = None
        
        # Initialize systems
        self.email_notifier = EmailNotifier()
        self.alarm_system = AlarmSystem()
        
        # Detection settings
        self.confidence_threshold = Config.CONFIDENCE_THRESHOLD
        self.detection_cooldown = Config.DETECTION_COOLDOWN
        self.last_alert_time = 0
        
        # Class labels
        self.class_labels = ['normal', 'fire', 'smoke']
        
        # Camera settings
        self.camera_index = Config.CAMERA_INDEX
        self.frame_width = Config.FRAME_WIDTH
        self.frame_height = Config.FRAME_HEIGHT
        
        print("🔥 Fire and Smoke Detector initialized!")
    
    def preprocess_frame(self, frame):
        """
        Preprocess frame for model prediction
        
        Args:
            frame (numpy.ndarray): Input frame
        
        Returns:
            numpy.ndarray: Preprocessed frame
        """
        # Resize to model input size
        img = cv2.resize(frame, Config.IMG_SIZE)
        # Convert BGR to RGB
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        # Expand dimensions for batch
        img = np.expand_dims(img, axis=0)
        return img
    
    def detect_with_model(self, frame):
        """
        Detect fire/smoke using ML model
        
        Args:
            frame (numpy.ndarray): Input frame
        
        Returns:
            tuple: (detection_type, confidence)
        """
        if self.model is None:
            return None, 0.0
        
        # Preprocess
        processed_frame = self.preprocess_frame(frame)
        
        # Predict
        predictions = self.model.predict(processed_frame, verbose=0)
        class_idx = np.argmax(predictions[0])
        confidence = predictions[0][class_idx]
        
        detection_type = self.class_labels[class_idx]
        
        return detection_type, confidence
    
    def detect_with_color(self, frame):
        """
        Fallback: Detect fire/smoke using color-based method
        
        Args:
            frame (numpy.ndarray): Input frame
        
        Returns:
            tuple: (detection_type, confidence)
        """
        # Convert to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Fire color range (red-orange-yellow)
        fire_lower1 = np.array([0, 50, 50])
        fire_upper1 = np.array([35, 255, 255])
        fire_lower2 = np.array([160, 50, 50])
        fire_upper2 = np.array([180, 255, 255])
        
        # Smoke color range (gray)
        smoke_lower = np.array([0, 0, 100])
        smoke_upper = np.array([180, 50, 220])
        
        # Create masks
        fire_mask1 = cv2.inRange(hsv, fire_lower1, fire_upper1)
        fire_mask2 = cv2.inRange(hsv, fire_lower2, fire_upper2)
        fire_mask = cv2.bitwise_or(fire_mask1, fire_mask2)
        
        smoke_mask = cv2.inRange(hsv, smoke_lower, smoke_upper)
        
        # Calculate percentages
        fire_percentage = (np.sum(fire_mask > 0) / fire_mask.size) * 100
        smoke_percentage = (np.sum(smoke_mask > 0) / smoke_mask.size) * 100
        
        # Determine detection
        if fire_percentage > 5:  # More than 5% of frame is fire-colored
            return 'fire', min(fire_percentage / 10, 1.0)
        elif smoke_percentage > 10:  # More than 10% of frame is smoke-colored
            return 'smoke', min(smoke_percentage / 15, 1.0)
        else:
            return 'normal', 0.0
    
    def handle_detection(self, detection_type, confidence, frame):
        """
        Handle detection event: trigger alarm and send email
        
        Args:
            detection_type (str): Type of detection
            confidence (float): Detection confidence
            frame (numpy.ndarray): Current frame
        """
        current_time = time.time()
        
        # Check cooldown period
        if current_time - self.last_alert_time < self.detection_cooldown:
            return
        
        # Check if detection is significant
        if detection_type in ['fire', 'smoke'] and confidence >= self.confidence_threshold:
            print(f"\n{'='*60}")
            print(f"🚨 ALERT: {detection_type.upper()} DETECTED!")
            print(f"Confidence: {confidence * 100:.2f}%")
            print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"{'='*60}\n")
            
            # Trigger alarm
            self.alarm_system.play_alarm(duration=Config.ALARM_DURATION)
            
            # Send email notification
            self.email_notifier.send_alert(detection_type, frame, confidence)
            
            # Update last alert time
            self.last_alert_time = current_time
    
    def draw_detection_info(self, frame, detection_type, confidence):
        """
        Draw detection information on frame
        
        Args:
            frame (numpy.ndarray): Input frame
            detection_type (str): Detection type
            confidence (float): Confidence score
        
        Returns:
            numpy.ndarray: Frame with annotations
        """
        # Choose color based on detection
        if detection_type == 'fire':
            color = (0, 0, 255)  # Red
            status = "FIRE DETECTED!"
        elif detection_type == 'smoke':
            color = (128, 128, 128)  # Gray
            status = "SMOKE DETECTED!"
        else:
            color = (0, 255, 0)  # Green
            status = "Normal"
        
        # Draw background rectangle
        cv2.rectangle(frame, (10, 10), (400, 100), (0, 0, 0), -1)
        
        # Draw text
        cv2.putText(frame, status, (20, 40), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        cv2.putText(frame, f"Confidence: {confidence * 100:.2f}%", (20, 70),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Draw timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(frame, timestamp, (20, 95),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return frame
    
    def run(self, source=0):
        """
        Run real-time detection
        
        Args:
            source: Video source (0 for webcam, or video file path)
        """
        # Open video capture
        cap = cv2.VideoCapture(source)
        
        if not cap.isOpened():
            print("❌ Error: Could not open video source")
            return
        
        # Set camera properties
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.frame_width)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.frame_height)
        
        print("\n🎥 Starting detection...")
        print("Press 'q' to quit, 's' to save screenshot")
        print("-" * 60)
        
        frame_count = 0
        
        try:
            while True:
                ret, frame = cap.read()
                
                if not ret:
                    print("❌ Error: Could not read frame")
                    break
                
                frame_count += 1
                
                # Perform detection every 5 frames for efficiency
                if frame_count % 5 == 0:
                    # Try ML model first, fallback to color detection
                    if self.model is not None:
                        detection_type, confidence = self.detect_with_model(frame)
                    else:
                        detection_type, confidence = self.detect_with_color(frame)
                    
                    # Handle detection
                    self.handle_detection(detection_type, confidence, frame)
                    
                    # Draw info on frame
                    frame = self.draw_detection_info(frame, detection_type, confidence)
                
                # Display frame
                cv2.imshow('Fire and Smoke Detection System', frame)
                
                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    print("\n👋 Stopping detection...")
                    break
                elif key == ord('s'):
                    filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                    cv2.imwrite(filename, frame)
                    print(f"📸 Screenshot saved: {filename}")
        
        except KeyboardInterrupt:
            print("\n👋 Detection interrupted by user")
        
        finally:
            # Cleanup
            cap.release()
            cv2.destroyAllWindows()
            self.alarm_system.stop_alarm()
            print("✅ Detection stopped successfully")

if __name__ == "__main__":
    # Create and run detector
    detector = FireSmokeDetector()
    detector.run(source=0)  # Use 0 for webcam, or provide video file path
