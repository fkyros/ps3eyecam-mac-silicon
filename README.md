# PS3 Eye Camera on macOS Apple Silicon (M1/M2/M3)

This project provides a modern driver and Python interface for using the Sony PlayStation 3 Eye camera on Apple Silicon Macs. Since the PS3 Eye is not a standard UVC camera, it requires a custom driver to communicate via `libusb`.

## 🚀 Modern macOS Silicon Port
This project is a modern adaptation of the legacy PS3 Eye driver. Since the original repositories are over 10 years old and do not support modern Mac hardware, we have:
- **Compiled the core C++ driver for `arm64`** (Apple Silicon M1/M2/M3).
- **Developed a Python `ctypes` wrapper** for high-performance frame capture.
- **Created an automation bridge** for OBS Virtual Camera support on modern macOS.

## 🛠 Prerequisites
1. **Homebrew**: [Install Homebrew](https://brew.sh/).
2. **libusb**: `brew install libusb`
3. **OBS Studio**: `brew install --cask obs` (Required for Virtual Camera support).

## 📂 Project Structure
- **`run_virtual_camera.sh`**: (Entry Point) Starts the headless virtual camera for 3rd party apps.
- **`show_window_preview.sh`**: (Entry Point) Shows a live camera window for OBS Window Capture.
- **`src/`**: Contains the core logic and pre-compiled driver.

## 🎥 Usage
### For Window Preview (OBS Window Capture)
1. Run the preview script:
   ```bash
   ./show_window_preview.sh
   ```
2. In OBS, add a **Window Capture** source and select the "PS3 Eye Preview" window.

### For Discord / Zoom / Teams (Headless)
1. Run the main script:
   ```bash
   ./run_virtual_camera.sh
   ```
2. In OBS Studio, click **"Start Virtual Camera"**.
3. In your target app (Discord, Zoom), select **"OBS Virtual Camera"** as your device.

## ⚠️ Why OBS is Required
On macOS, 3rd party applications like Discord, Zoom, and Teams can only "see" cameras that are registered as **CoreMediaIO System Extensions**. Developing a custom system extension requires an official Apple Developer certificate ($99/year).

By using **OBS Studio** as a bridge, we can "piggyback" on their approved and signed Virtual Camera extension, allowing your PS3 Eye to work across all macOS applications for free.

## 🔧 Hardware Control
The `src/ps3eye_wrapper.py` allows you to manually control the camera sensors (Gain, Exposure, White Balance, etc.). You can modify these parameters in your scripts to get the perfect image for your environment.

## 🏗 Building from Source (Optional)
The included `libps3eye.dylib` is pre-compiled for **Apple Silicon (arm64)**. If you are on an Intel Mac or want to recompile it yourself, follow these steps:

1. **Clone the source**:
   ```bash
   git clone https://github.com/inspirit/PS3EYEDriver.git
   cd PS3EYEDriver/src
   ```
2. **Compile the Shared Library**:
   Run the following command to generate the `.dylib` for your specific architecture:
   ```bash
   # For Apple Silicon (M1/M2/M3):
   g++ -shared -o libps3eye.dylib ps3eye.cpp ps3eye_capi.cpp -fPIC -std=c++11 -O3 $(pkg-config --cflags --libs libusb-1.0) -I.

   # For Intel Macs:
   g++ -shared -o libps3eye.dylib ps3eye.cpp ps3eye_capi.cpp -fPIC -std=c++11 -O3 $(pkg-config --cflags --libs libusb-1.0) -I. -arch x86_64
   ```
3. **Move the library**: Copy the resulting `libps3eye.dylib` into the `src/` folder of this project.

## 📜 Credits & Acknowledgments
- **[inspirit/PS3EYEDriver](https://github.com/inspirit/PS3EYEDriver)**: Provided the foundational C++ logic for the OV534 bridge and USB communication protocol.
- **[pyvirtualcam](https://github.com/letmaik/pyvirtualcam)**: Used for bridging the camera stream into macOS virtual video devices.
- **Gemini CLI**: Ported the driver to Apple Silicon, developed the Python integration, and streamlined the macOS automation.
