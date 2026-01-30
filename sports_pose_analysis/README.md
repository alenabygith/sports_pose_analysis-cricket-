Pose Based Cricket Batting Analysis.
Overview:

In this assignment, pose estimation on a side-on video is used to analyze the movement of a cricketer batsman. It was supposed to learn body mechanics in batting instead of categorize the types of shots.

Approach:

Used a pretrained MediaPipe Pose model to identify full-body keypoints.

Created skeleton overlay to check pose tracking.

Frame-wise joint coordinates obtained were extracted into a CSV file.

Calculated pose data metrics of movement.

There was no model training because it was focused on interpretation.

Metrics Used:

Knee angle angle it involves posture and weight transfer.

Elbow positioning = bat swing mechanics.

Stability of hips (deviation) → stability in movement.

The change in these values with the change of frames was observed using graphs.

Key Observations:

Decreased knee angle when in the shot phase and this implies weight transfer.

Swing with controlled extension had increased elbow angle.

Good hip variance indicated stable balance of lower extremities.

Limitations:

Minor jitter when moving through a bat very fast.

There was an occlusion of keypoint with the rear leg.

Monocamera shot restricts the perception of depth.

Future Improvements:

Data collection in terms of cricket specific poses.

Jitter reduction through temporal smoothing.

Pose-based feature classification of features.

Conclusion:

This project shows that pose estimation can be applied to transform raw sport video into decoding biomechanics information through simple and understandable measures.