"""
Test fire and smoke detection on video files or images
Useful for testing without a webcam
"""

import cv2
import sys
from detector import FireSmokeDetector

def test_on_video(video_path):
    """
    Test detection on a video file
    
    Args:
        video_path (str): Path to video file
    """
    print(f"Testing on video: {video_path}")
    detector = FireSmokeDetector()
    detector.run(source=video_path)

def test_on_image(image_path):
    """
    Test detection on a single image
    
    Args:
        image_path (str): Path to image file
    """
    print(f"Testing on image: {image_path}")
    
    # Load image
    frame = cv2.imread(image_path)
    
    if frame is None:
        print(f"❌ Error: Could not load image from {image_path}")
        return
    
    # Create detector
    detector = FireSmokeDetector()
    
    # Perform detection
    if detector.model is not None:
        detection_type, confidence = detector.detect_with_model(frame)
    else:
        detection_type, confidence = detector.detect_with_color(frame)
    
    print(f"\nDetection Result:")
    print(f"Type: {detection_type}")
    print(f"Confidence: {confidence * 100:.2f}%")
    
    # Draw info and display
    frame = detector.draw_detection_info(frame, detection_type, confidence)
    
    cv2.imshow('Detection Result', frame)
    print("\nPress any key to close...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def main():
    """Main function"""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python video_test.py <video_file>  - Test on video")
        print("  python video_test.py <image_file>  - Test on image")
        print("\nExample:")
        print("  python video_test.py test_video.mp4")
        print("  python video_test.py fire_image.jpg")
        return
    
    file_path = sys.argv[1]
    
    # Check file extension
    if file_path.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
        test_on_video(file_path)
    elif file_path.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
        test_on_image(file_path)
    else:
        print("❌ Unsupported file format")
        print("Supported formats:")
        print("  Video: .mp4, .avi, .mov, .mkv")
        print("  Image: .jpg, .jpeg, .png, .bmp")

if __name__ == "__main__":
    main()
