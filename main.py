import cv2
import time
import torch
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8n.pt")
# GPU
if torch.cuda.is_available():
    model.to("cuda")
    print("Running on GPU")
else:
    print("Running on CPU")

# Open webcam
cap = cv2.VideoCapture(0)

# Webcam resolution
cap.set(3, 1280)
cap.set(4, 720)

prev_time = 0

# Fullscreen window
cv2.namedWindow(
    "Object Detection & Tracking",
    cv2.WND_PROP_FULLSCREEN
)

cv2.setWindowProperty(
    "Object Detection & Tracking",
    cv2.WND_PROP_FULLSCREEN,
    cv2.WINDOW_FULLSCREEN
)

while True:

    # Read frame
    ret, frame = cap.read()

    if not ret:
        break

    # Detection + Tracking
    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        conf=0.6
    )

    # Draw boxes
    annotated_frame = results[0].plot()

    # FPS
    current_time = time.time()
    fps = 1 / (current_time - prev_time)
    prev_time = current_time

    # Object count
    object_count = len(results[0].boxes)

    # UI Text
    cv2.putText(
        annotated_frame,
        "AI Object Detection & Tracking System",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    cv2.putText(
        annotated_frame,
        f"FPS: {int(fps)}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        annotated_frame,
        f"Objects Detected: {object_count}",
        (20, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 0),
        2
    )

    cv2.putText(
        annotated_frame,
        "Press Q to Exit",
        (20, 160),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    # Show fullscreen output
    cv2.imshow(
        "Object Detection & Tracking",
        annotated_frame
    )

    # Exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()