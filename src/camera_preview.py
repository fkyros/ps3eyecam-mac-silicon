import cv2
import os
from ps3eye_wrapper import PS3EyeCamera

try:
    # Initialize the PS3 Eye camera
    # Standard: 640x480 @ 60fps
    cap = PS3EyeCamera(index=0, width=640, height=480, fps=60)
except Exception as e:
    print(f"Failed to open camera: {e}")
    exit()

print("Camera opened. Press 'q' on the window or Ctrl+C in terminal to quit.")
try:
    while True:
        frame = cap.grab_frame()
        cv2.imshow("PS3 Eye Preview", frame)
        
        # Check for 'q' key every 1ms
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
            
except KeyboardInterrupt:
    print("\nStopping...")
    # Immediate exit to bypass buggy libusb cleanup on macOS signals
    os._exit(0)
finally:
    cap.close()
    cv2.destroyAllWindows()
