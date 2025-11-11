# Importing the necessary libraries

import cv2  # for image processing
import mediapipe as mp  # for hand tracking
import numpy as np  # for numerical operations
import os  # for file operations
import time  # for time operations


# MediaPipe Setup 
mp_hands = mp.solutions.hands # Load the hands model to detect hands 
mp_draw = mp.solutions.drawing_utils

# Drawing Styles 
landmark_style = mp_draw.DrawingSpec(
    color=(0,200,255), # BGR to (Orange, Yellow, Red)
    thickness=2, 
    circle_radius=4
)

# Style for the connections between the landmarks
connection_style = mp_draw.DrawingSpec(
    color=(255,255,255), # BGR to (White)
    thickness = 1, 
    circle_radius = 1
)

# Webcam Input Setup 
cap = cv2.VideoCapture(0)
print("Starting webcam feed... Press 'Esc' to quit.")

# Get the webcam's frame width and height
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 20  # We'll set a standard 20 FPS for the output

# Define the output file name
OUTPUT_FILENAME = 'ar_recording.avi'

# Define the codec (the "format" for the video)
fourcc = cv2.VideoWriter_fourcc(*'XVID')

# Create the VideoWriter object
# This object will write the video to OUTPUT_FILENAME
out = cv2.VideoWriter(OUTPUT_FILENAME, fourcc, fps, (frame_width, frame_height))

# Main Loop 
with mp_hands.Hands(
    max_num_hands = 2, 
    min_detection_confidence = 0.7,
    min_tracking_confidence = 0.5, 
) as hands : 
    while True: 
        ret, frame = cap.read()
        if not ret: 
            print("Failed to capture frame from webcam. ")
            break
        # Flip the frame for a mirror-view
        frame = cv2.flip(frame,1)

        # Convert the frame to RGB for MediaPipe
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Process the frame to find hands 
        results = hands.process(frame_rgb)

        # Drwaing results 
        if results.multi_hand_landmarks: 
            for hand_landmarks in results.multi_hand_landmarks:
                # 1. Draw the landmarks
                mp_draw.draw_landmarks(
                    frame, 
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS,
                    landmark_style,
                    connection_style
                )

                # 2. Draw the Custom AR HUD (Head-Up-Display)
                lm = hand_landmarks.landmark
                h, w, _ = frame.shape

                try: 
                    # Draw radiating circles from the palm
                    cv2.circle(frame, (palm_x, palm_y), 60, hud_color, 2)
                    cv2.circle(frame, (palm_x, palm_y), 100, hud_color, 2)
                    cv2.circle(frame, (palm_x, palm_y), 140, hud_color, 2)

                    # Draw text
                    cv2.putText(
                        frame, "85??",
                        (palm_x + 70, palm_y - 70),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1.5, (255, 255, 255), 2
                    )
                except Exception as e:
                    # Catch errors if landmarks are temporarily out of view
                    pass 

        # Display the frame
        cv2.imshow("Hand Tracking with AR HUD", frame)

        # Exit on 'Esc' key press
        if cv2.waitKey(10) & 0xFF == 27:
            break

# clean up 
cap.release()
out.release()
cv2.destroyAllWindows()
print(f"Success! Video saved as {OUTPUT_FILENAME}")