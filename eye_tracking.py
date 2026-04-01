import cv2
import mediapipe as mp
import time

# Initialize MediaPipe
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

# Eye landmark indices (important points)
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

def calculate_eye_aspect_ratio(landmarks, eye_points, w, h):
    points = []

    for point in eye_points:
        x = int(landmarks[point].x * w)
        y = int(landmarks[point].y * h)
        points.append((x, y))

    # vertical distances
    vertical1 = abs(points[1][1] - points[5][1])
    vertical2 = abs(points[2][1] - points[4][1])

    # horizontal distance
    horizontal = abs(points[0][0] - points[3][0])

    ear = (vertical1 + vertical2) / (2.0 * horizontal)
    return ear


def start_eye_tracking():
    cap = cv2.VideoCapture(0)

    blink_count = 0
    last_blink_time = time.time()

    with mp_face_mesh.FaceMesh(
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    ) as face_mesh:

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            h, w, _ = frame.shape

            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = face_mesh.process(rgb_frame)

            if results.multi_face_landmarks:
                for face_landmarks in results.multi_face_landmarks:

                    # Draw landmarks
                    mp_drawing.draw_landmarks(
                        frame,
                        face_landmarks,
                        mp_face_mesh.FACEMESH_CONTOURS
                    )

                    landmarks = face_landmarks.landmark

                    # Calculate EAR
                    left_ear = calculate_eye_aspect_ratio(landmarks, LEFT_EYE, w, h)
                    right_ear = calculate_eye_aspect_ratio(landmarks, RIGHT_EYE, w, h)

                    ear = (left_ear + right_ear) / 2.0

                    # Blink detection
                    if ear < 0.25:
                        blink_count += 1
                        last_blink_time = time.time()

                    # Display info
                    cv2.putText(frame, f"Blink Count: {blink_count}", (30, 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                    cv2.putText(frame, f"EAR: {round(ear, 2)}", (30, 90),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

                    # Eye strain alert
                    if time.time() - last_blink_time > 10:
                        cv2.putText(frame, "BLINK YOUR EYES!", (30, 130),
                                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

            cv2.imshow("Eye Wellness Tracker", frame)

            if cv2.waitKey(1) & 0xFF == 27:  # Press ESC to exit
                break

    cap.release()
    cv2.destroyAllWindows()