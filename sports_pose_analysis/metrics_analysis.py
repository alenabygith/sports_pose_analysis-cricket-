import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load keypoints
df = pd.read_csv("keypoints.csv")

# Helper function to calculate angle
def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    ba = a - b
    bc = c - b

    cosine_angle = np.dot(ba, bc) / (
        np.linalg.norm(ba) * np.linalg.norm(bc)
    )

    angle = np.degrees(np.arccos(cosine_angle))
    return angle

# -----------------------------
# METRIC 1: KNEE ANGLE
# -----------------------------

knee_angles = []

frames = df["frame"].unique()

for frame in frames:
    frame_data = df[df["frame"] == frame]

    try:
        hip = frame_data[frame_data["joint"] == "LEFT_HIP"][["x", "y"]].values[0]
        knee = frame_data[frame_data["joint"] == "LEFT_KNEE"][["x", "y"]].values[0]
        ankle = frame_data[frame_data["joint"] == "LEFT_ANKLE"][["x", "y"]].values[0]

        angle = calculate_angle(hip, knee, ankle)
        knee_angles.append(angle)

    except:
        continue

# -----------------------------
# METRIC 2: ELBOW ANGLE
# -----------------------------

elbow_angles = []

for frame in frames:
    frame_data = df[df["frame"] == frame]

    try:
        shoulder = frame_data[frame_data["joint"] == "LEFT_SHOULDER"][["x", "y"]].values[0]
        elbow = frame_data[frame_data["joint"] == "LEFT_ELBOW"][["x", "y"]].values[0]
        wrist = frame_data[frame_data["joint"] == "LEFT_WRIST"][["x", "y"]].values[0]

        angle = calculate_angle(shoulder, elbow, wrist)
        elbow_angles.append(angle)

    except:
        continue

# -----------------------------
# METRIC 3: STABILITY (HIP MOVEMENT)
# -----------------------------

hip_positions = df[df["joint"] == "LEFT_HIP"][["x", "y"]]
hip_variance = hip_positions.var().mean()

# -----------------------------
# RESULTS
# -----------------------------

print("Average Knee Angle:", np.mean(knee_angles))
print("Average Elbow Angle:", np.mean(elbow_angles))
print("Hip Stability Variance:", hip_variance)

# Plot angles
plt.figure()
plt.plot(knee_angles)
plt.title("Knee Angle Over Time")
plt.xlabel("Frame")
plt.ylabel("Angle (degrees)")
plt.show()

plt.figure()
plt.plot(elbow_angles)
plt.title("Elbow Angle Over Time")
plt.xlabel("Frame")
plt.ylabel("Angle (degrees)")
plt.show()
