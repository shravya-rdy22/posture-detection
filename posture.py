import cv2
import mediapipe as mp
import numpy as np

# Initialize MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

# Drawing utility
mp_draw = mp.solutions.drawing_utils

# Start webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

# Counters
good_frames = 0
total_frames = 0

while True:

    success, frame = cap.read()

    if not success:
        break

    # Flip webcam
    frame = cv2.flip(frame, 1)

    # Convert BGR to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process pose
    results = pose.process(rgb)

    # Get frame dimensions
    h, w, c = frame.shape

    # Default message
    posture_text = "Detecting..."
    color = (255, 255, 255)

    # If landmarks detected
    if results.pose_landmarks:

        landmarks = results.pose_landmarks.landmark

        # Left shoulder
        shoulder = landmarks[
            mp_pose.PoseLandmark.LEFT_SHOULDER
        ]

        # Left ear
        ear = landmarks[
            mp_pose.PoseLandmark.LEFT_EAR
        ]

        # Convert to pixel values
        shoulder_x = int(shoulder.x * w)
        shoulder_y = int(shoulder.y * h)

        ear_x = int(ear.x * w)
        ear_y = int(ear.y * h)

        # Draw points
        cv2.circle(
            frame,
            (shoulder_x, shoulder_y),
            8,
            (255, 255, 255),
            -1
        )

        cv2.circle(
            frame,
            (ear_x, ear_y),
            8,
            (255, 255, 255),
            -1
        )

        # Neck alignment distance
        distance = abs(ear_x - shoulder_x)

        total_frames += 1

        # GOOD POSTURE
        if distance < 40:

            posture_text = "GOOD POSTURE"
            color = (0, 255, 0)

            good_frames += 1

        # BAD POSTURE
        else:

            posture_text = "FIX YOUR POSTURE"
            color = (0, 0, 255)

        # Draw skeleton
        mp_draw.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            mp_draw.DrawingSpec(
                color=color,
                thickness=3,
                circle_radius=3
            ),
            mp_draw.DrawingSpec(
                color=color,
                thickness=3
            )
        )

        # Calculate posture percentage
        percentage = int(
            (good_frames / total_frames) * 100
        )

        # Display posture text
        cv2.putText(
            frame,
            posture_text,
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            color,
            3
        )

        # Display percentage
        cv2.putText(
            frame,
            f"Good Posture: {percentage}%",
            (30, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (255, 255, 255),
            2
        )

    # Show output
    cv2.imshow(
        "AI Posture Detection System",
        frame
    )

    # Press q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()