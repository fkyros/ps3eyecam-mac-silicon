import ctypes
import os
import numpy as np

# Load the shared library
lib_path = os.path.join(os.path.dirname(__file__), 'libps3eye.dylib')
if not os.path.exists(lib_path):
    raise FileNotFoundError(f"Could not find libps3eye.dylib at {lib_path}. Please ensure the driver is in the same folder as this script.")

lib = ctypes.CDLL(lib_path)

# Define types
class PS3Eye(ctypes.Structure):
    pass

PS3Eye_p = ctypes.POINTER(PS3Eye)

# Enums
class PS3EyeFormat:
    BAYER = 0
    BGR = 1
    RGB = 2

class PS3EyeParam:
    AUTO_GAIN = 0
    GAIN = 1
    AUTO_WHITEBALANCE = 2
    EXPOSURE = 3
    SHARPNESS = 4
    CONTRAST = 5
    BRIGHTNESS = 6
    HUE = 7
    REDBALANCE = 8
    BLUEBALANCE = 9
    GREENBALANCE = 10
    HFLIP = 11
    VFLIP = 12

# Function prototypes
lib.ps3eye_init.restype = None
lib.ps3eye_uninit.restype = None
lib.ps3eye_count_connected.restype = ctypes.c_int
lib.ps3eye_open.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int]
lib.ps3eye_open.restype = PS3Eye_p
lib.ps3eye_grab_frame.argtypes = [PS3Eye_p, ctypes.c_void_p]
lib.ps3eye_grab_frame.restype = None
lib.ps3eye_close.argtypes = [PS3Eye_p]
lib.ps3eye_close.restype = None
lib.ps3eye_set_parameter.argtypes = [PS3Eye_p, ctypes.c_int, ctypes.c_int]
lib.ps3eye_set_parameter.restype = ctypes.c_int

class PS3EyeCamera:
    def __init__(self, index=0, width=640, height=480, fps=60):
        lib.ps3eye_init()
        count = lib.ps3eye_count_connected()
        if count == 0:
            raise RuntimeError("No PS3 Eye cameras found.")
        if index >= count:
            raise IndexError(f"Camera index {index} out of range (found {count} cameras).")
        
        self.width = width
        self.height = height
        self.eye = lib.ps3eye_open(index, width, height, fps, PS3EyeFormat.BGR)
        if not self.eye:
            raise RuntimeError("Failed to open PS3 Eye camera.")
        
        # Buffer for the frame
        self.frame_buffer = np.zeros((height, width, 3), dtype=np.uint8)

    def grab_frame(self):
        lib.ps3eye_grab_frame(self.eye, self.frame_buffer.ctypes.data)
        return self.frame_buffer.copy()

    def set_parameter(self, param, value):
        return lib.ps3eye_set_parameter(self.eye, param, value)

    def close(self):
        if self.eye:
            lib.ps3eye_close(self.eye)
            self.eye = None
        # We skip ps3eye_uninit() on macOS because it often causes a 
        # libusb mutex assertion failure during process exit.
        # lib.ps3eye_uninit()

    def __del__(self):
        self.close()

if __name__ == "__main__":
    import cv2
    try:
        cam = PS3EyeCamera()
        print("Camera opened. Press 'q' to quit.")
        while True:
            frame = cam.grab_frame()
            cv2.imshow("PS3 Eye (ctypes)", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    finally:
        cv2.destroyAllWindows()
