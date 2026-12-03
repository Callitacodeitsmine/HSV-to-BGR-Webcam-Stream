# HSV-to-BGR Webcam Stream

A Python script using **OpenCV** that captures real-time video from a webcam or video file, applies **HSV-to-BGR** color conversion (`cv2.COLOR_HSV2BGR`), and displays each frame in a window until exited.

## Features
- **HSV-to-BGR Conversion:** Converts HSV images back to BGR using `cv2.cvtColor(..., cv2.COLOR_HSV2BGR)` (for 8-bit images in OpenCV, Hue is scaled to `0..180`).
- **Configurable Input Source & Format:** Set `VIDEO_SOURCE` to a camera index (`0` by default) or video file path, and set `INPUT_IS_HSV` depending on whether incoming frames are already in HSV or standard BGR.
- **Safe Cleanup:** Checks stream readiness and frame reads, and releases the camera and OpenCV windows when pressing `e` or reaching the end of a file.

## Result

<div align="center">
<img src="Result/image.png" width="150">
<img src="Result/input_bgr.png" width="150">
<img src="Result/input_h.png" width="150">
<img src="Result/input_s.png" width="150">
<img src="Result/input_v.png" width="150">
</div>

## Prerequisites
- **Python 3.8+**
- **OpenCV (`opencv-python`)**:
  ```bash
  pip install opencv-python
