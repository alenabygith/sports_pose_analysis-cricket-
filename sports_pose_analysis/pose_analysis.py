import cv2
import mediapipe as mp
import numpy as np
import pandas as pd

print("Program started...")

# Initialize MediaPipe
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

pose = mp_pose.Pose(
    static_image_mode=False,
    model_complexity=1,
    enable_segmentation=False,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Load video
video_path = "SampleSideonSideBatting.mov"
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("ERROR: Could not open video")
    exit()

print("Video loaded successfully")

# Video properties
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

# Output video
out = cv2.VideoWriter(
    "skeleton_overlay.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (width, height)
)

keypoints_data = []
frame_count = 0

# Process video
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(rgb)

    # Draw skeleton
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        # Save keypoints
        for idx, landmark in enumerate(results.pose_landmarks.landmark):
            keypoints_data.append({
                "frame": frame_count,
                "joint": mp_pose.PoseLandmark(idx).name,
                "x": landmark.x,
                "y": landmark.y,
                "visibility": landmark.visibility
            })

    cv2.imshow("Pose Estimation", frame)
    out.write(frame)

    if cv2.waitKey(20) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()

# Save CSV
df = pd.DataFrame(keypoints_data)
df.to_csv("keypoints.csv", index=False)

print("Keypoints saved to keypoints.csv")
print("Program completed")
