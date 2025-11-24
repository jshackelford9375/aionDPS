"""
Screen capture module for reading combat text from the game window
"""

import mss
import cv2
import numpy as np
import pytesseract
from PIL import Image
from typing import List, Tuple, Optional
import threading
import time


class ScreenCapture:
    """Captures and reads text from a specified screen region"""
    
    def __init__(self):
        self.monitor_region = None
        self.is_capturing = False
        self.capture_thread = None
        self.callback = None
        self.capture_interval = 0.1  # seconds between captures (10 FPS)
        self.last_text = set()  # Track previously seen text to avoid duplicates
        self.last_text_timestamp = {}  # Track when each line was seen
        self.text_expiry = 2.0  # Forget text after N seconds to allow re-parsing
        
        # OCR configuration for better accuracy
        self.tesseract_config = r'--oem 3 --psm 6'
        
    def set_region(self, x: int, y: int, width: int, height: int):
        """Set the screen region to capture"""
        self.monitor_region = {
            "left": x,
            "top": y,
            "width": width,
            "height": height
        }
        
    def preprocess_image(self, image: np.ndarray) -> np.ndarray:
        """Preprocess image for better OCR accuracy"""
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Apply thresholding to make text more readable
        # You may need to adjust these values based on your game's UI
        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(thresh)
        
        # Increase contrast
        contrast = cv2.convertScaleAbs(denoised, alpha=1.5, beta=0)
        
        return contrast
        
    def capture_text(self) -> List[str]:
        """Capture and extract text from the specified region"""
        if not self.monitor_region:
            return []
            
        try:
            with mss.mss() as sct:
                # Capture the screen region
                screenshot = sct.grab(self.monitor_region)
                
                # Convert to numpy array
                img = np.array(screenshot)
                
                # Preprocess for better OCR
                processed = self.preprocess_image(img)
                
                # Perform OCR
                text = pytesseract.image_to_string(processed, config=self.tesseract_config)
                
                # Split into lines and clean up
                lines = [line.strip() for line in text.split('\n') if line.strip()]
                
                # Filter out lines we've already processed recently
                new_lines = []
                current_time = time.time()
                
                # Clean up old entries
                expired_lines = [line for line, timestamp in self.last_text_timestamp.items()
                               if current_time - timestamp > self.text_expiry]
                for line in expired_lines:
                    del self.last_text_timestamp[line]
                    self.last_text.discard(line)
                
                # Check for new lines
                for line in lines:
                    if line not in self.last_text:
                        new_lines.append(line)
                        self.last_text.add(line)
                        self.last_text_timestamp[line] = current_time
                
                return new_lines
                
        except Exception as e:
            print(f"Error capturing text: {e}")
            return []
            
    def start_monitoring(self, callback):
        """Start monitoring the screen region and call callback with new text"""
        if self.is_capturing:
            return
            
        if not self.monitor_region:
            raise ValueError("Monitor region not set. Call set_region() first.")
            
        self.callback = callback
        self.is_capturing = True
        self.last_text = set()
        self.last_text_timestamp = {}
        
        # Start capture thread
        self.capture_thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.capture_thread.start()
        
    def stop_monitoring(self):
        """Stop monitoring the screen"""
        self.is_capturing = False
        if self.capture_thread:
            self.capture_thread.join(timeout=2.0)
            
    def _capture_loop(self):
        """Main capture loop running in background thread"""
        while self.is_capturing:
            try:
                lines = self.capture_text()
                
                if lines and self.callback:
                    # Call the callback with new lines
                    self.callback(lines)
                    
            except Exception as e:
                print(f"Error in capture loop: {e}")
                
            time.sleep(self.capture_interval)
            
    def test_capture(self) -> Image.Image:
        """Capture and return the current screen region as an image for testing"""
        if not self.monitor_region:
            raise ValueError("Monitor region not set. Call set_region() first.")
            
        with mss.mss() as sct:
            screenshot = sct.grab(self.monitor_region)
            return Image.frombytes('RGB', screenshot.size, screenshot.rgb)


class RegionSelector:
    """Helper class to select screen region interactively"""
    
    @staticmethod
    def get_full_screen_size() -> Tuple[int, int]:
        """Get the full screen dimensions"""
        with mss.mss() as sct:
            monitor = sct.monitors[1]  # Primary monitor
            return monitor["width"], monitor["height"]
    
    @staticmethod
    def create_selection_window():
        """Create a semi-transparent overlay for region selection"""
        # This would typically use tkinter or another GUI library
        # to create a draggable selection box
        # For now, we'll provide manual input
        pass
