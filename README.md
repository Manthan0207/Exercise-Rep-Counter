A real-time fitness tool that tracks bicep curls using your webcam.

This script uses MediaPipe for pose estimation, OpenCV for video capture and
display, and NumPy for calculating joint angles. It identifies key body landmarks,
measures the angle at the elbow, and counts repetitions when a full curl is detected.

Features:
- Tracks both left and right arms independently
- Counts bicep curl repetitions in real time
- Displays the live rep counter on screen
- Press 'q' to quit the application