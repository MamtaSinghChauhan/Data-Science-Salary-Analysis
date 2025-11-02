import pygame
import time
import threading
from config import Config

class AlarmSystem:
    """Handles alarm/buzzer functionality"""
    
    def __init__(self):
        pygame.mixer.init()
        self.is_playing = False
        self.alarm_thread = None
        
    def create_alarm_sound(self):
        """Create a simple alarm sound using pygame"""
        try:
            # Create a simple beep sound
            sample_rate = 22050
            duration = 0.5  # seconds
            frequency = 1000  # Hz
            
            # Generate sine wave
            import numpy as np
            t = np.linspace(0, duration, int(sample_rate * duration))
            wave = np.sin(2 * np.pi * frequency * t)
            
            # Convert to 16-bit data
            wave = (wave * 32767).astype(np.int16)
            
            # Create stereo sound
            stereo_wave = np.column_stack((wave, wave))
            
            # Create pygame sound
            sound = pygame.sndarray.make_sound(stereo_wave)
            return sound
            
        except Exception as e:
            print(f"Warning: Could not create alarm sound: {e}")
            return None
    
    def play_alarm(self, duration=5):
        """
        Play alarm sound for specified duration
        
        Args:
            duration (int): Duration in seconds
        """
        if self.is_playing:
            return
        
        self.is_playing = True
        
        def alarm_loop():
            try:
                sound = self.create_alarm_sound()
                if sound is None:
                    # Fallback: print alarm message
                    print("\n" + "="*50)
                    print("🚨 ALARM! FIRE/SMOKE DETECTED! 🚨")
                    print("="*50 + "\n")
                    time.sleep(duration)
                else:
                    end_time = time.time() + duration
                    while time.time() < end_time and self.is_playing:
                        sound.play()
                        time.sleep(0.6)  # Small gap between beeps
                        
            except Exception as e:
                print(f"Alarm error: {e}")
            finally:
                self.is_playing = False
        
        self.alarm_thread = threading.Thread(target=alarm_loop, daemon=True)
        self.alarm_thread.start()
    
    def stop_alarm(self):
        """Stop the alarm"""
        self.is_playing = False
        pygame.mixer.stop()
    
    def test_alarm(self):
        """Test the alarm system"""
        print("Testing alarm system...")
        self.play_alarm(duration=2)
        time.sleep(2.5)
        print("Alarm test complete!")
