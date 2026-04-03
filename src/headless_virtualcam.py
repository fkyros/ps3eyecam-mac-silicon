import pyvirtualcam
import numpy as np
import os
import time
from ps3eye_wrapper import PS3EyeCamera

def main():
    width, height, fps = 640, 480, 60
    
    try:
        # Initialize the PS3 Eye camera
        cam = PS3EyeCamera(index=0, width=width, height=height, fps=fps)
        print(f"PS3 Eye initialized: {width}x{height} @ {fps}fps")
    except Exception as e:
        print(f"Failed to open PS3 Eye: {e}")
        return

    # Initialize the Virtual Camera
    try:
        with pyvirtualcam.Camera(width=width, height=height, fps=fps, fmt=pyvirtualcam.PixelFormat.BGR) as vcam:
            print(f"Virtual Camera active: {vcam.device}")
            print("Feeding PS3 Eye to Virtual Camera... (Press Ctrl+C to stop)")
            
            while True:
                # 1. Grab frame from PS3 Eye (BGR format)
                frame = cam.grab_frame()
                
                # 2. Send to Virtual Camera
                vcam.send(frame)
                
                # 3. Sleep slightly to match target FPS
                vcam.sleep_until_next_frame()
                
    except KeyboardInterrupt:
        print("\nStopping...")
        # Immediate exit to bypass buggy libusb cleanup on macOS signals
        os._exit(0)
    except Exception as e:
        print(f"Virtual Camera error: {e}")
    finally:
        cam.close()

if __name__ == "__main__":
    main()
