from typing import Union
import cv2


def run_hsv_to_bgr_stream(
    video_source: Union[int, str] = 0,
    window_name: str = "Frame (HSV to BGR)",
    input_is_hsv: bool = False,
) -> None:
    """Capture video from a webcam or file, convert HSV frames to BGR, and display them."""
    cap = cv2.VideoCapture(video_source)

    if not cap.isOpened():
        raise RuntimeError(
            f"Could not open video source '{video_source}'. "
            "Set 'VIDEO_SOURCE' to a valid webcam index (e.g., 0, 1) or video file path (e.g., 'your_video.mp4')."
        )

    print(f"Streaming '{video_source}' with HSV-to-BGR conversion (H range 0..180 for 8-bit). Press 'e' to quit.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                print("End of stream or unable to read frame. Exiting.")
                break

            hsv_frame = frame if input_is_hsv else cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            bgr_frame = cv2.cvtColor(hsv_frame, cv2.COLOR_HSV2BGR)
            cv2.imshow(window_name, bgr_frame)

            if (cv2.waitKey(1) & 0xFF) == ord("e"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    # Replace 0 with another camera index (e.g., 1) or a video file path (e.g., "your_video.mp4").
    VIDEO_SOURCE = 0

    # Set to True if your source frames are already in HSV format; False when reading standard BGR frames.
    INPUT_IS_HSV = False

    run_hsv_to_bgr_stream(
        video_source=VIDEO_SOURCE,
        window_name="Frame (HSV to BGR)",
        input_is_hsv=INPUT_IS_HSV,
    )
