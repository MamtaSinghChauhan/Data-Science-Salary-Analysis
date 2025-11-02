import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from datetime import datetime
import cv2
from config import Config

class EmailNotifier:
    """Handles email notifications for fire and smoke detection"""
    
    def __init__(self):
        self.sender_email = Config.SENDER_EMAIL
        self.sender_password = Config.SENDER_PASSWORD
        self.receiver_email = Config.RECEIVER_EMAIL
        self.smtp_server = Config.SMTP_SERVER
        self.smtp_port = Config.SMTP_PORT
        self.enabled = Config.validate()
    
    def send_alert(self, detection_type, frame=None, confidence=0.0):
        """
        Send email alert with detection details
        
        Args:
            detection_type (str): Type of detection ('fire' or 'smoke')
            frame (numpy.ndarray): Current frame from camera
            confidence (float): Detection confidence score
        """
        if not self.enabled:
            print("Email notifications disabled. Skipping email alert.")
            return False
        
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = self.receiver_email
            msg['Subject'] = f'🚨 ALERT: {detection_type.upper()} DETECTED!'
            
            # Email body
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            body = f"""
            <html>
                <body>
                    <h2 style="color: red;">⚠️ FIRE AND SMOKE DETECTION ALERT ⚠️</h2>
                    <p><strong>Detection Type:</strong> {detection_type.upper()}</p>
                    <p><strong>Confidence:</strong> {confidence * 100:.2f}%</p>
                    <p><strong>Timestamp:</strong> {timestamp}</p>
                    <p><strong>Location:</strong> Camera Feed</p>
                    <hr>
                    <p style="color: red; font-weight: bold;">
                        IMMEDIATE ACTION REQUIRED!
                    </p>
                    <p>Please verify the situation and take appropriate safety measures.</p>
                </body>
            </html>
            """
            
            msg.attach(MIMEText(body, 'html'))
            
            # Attach image if frame is provided
            if frame is not None:
                # Save frame temporarily
                temp_image_path = 'temp_detection.jpg'
                cv2.imwrite(temp_image_path, frame)
                
                # Read and attach image
                with open(temp_image_path, 'rb') as f:
                    img_data = f.read()
                    image = MIMEImage(img_data, name='detection.jpg')
                    msg.attach(image)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(msg)
            
            print(f"✅ Email alert sent successfully to {self.receiver_email}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to send email: {str(e)}")
            return False
    
    def test_connection(self):
        """Test email connection"""
        if not self.enabled:
            print("Email notifications disabled.")
            return False
        
        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
            print("✅ Email connection test successful!")
            return True
        except Exception as e:
            print(f"❌ Email connection test failed: {str(e)}")
            return False
