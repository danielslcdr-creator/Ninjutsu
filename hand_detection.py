import cv2
import mediapipe as mp

# Initialiser MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Outil pour dessiner les points et les connexions
mp_draw = mp.solutions.drawing_utils

# Ouvrir la webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Erreur webcam")
        break

    # Inverser l'image pour un effet miroir
    frame = cv2.flip(frame, 1)

    # Convertir BGR -> RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Détecter les mains
    results = hands.process(rgb_frame)

    # Si une ou plusieurs mains sont détectées
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Dessiner les points et les connexions
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Afficher le numéro de chaque point
            for point_id, landmark in enumerate(hand_landmarks.landmark):
                h, w, c = frame.shape
                x = int(landmark.x * w)
                y = int(landmark.y * h)

                cv2.putText(
                    frame,
                    str(point_id),
                    (x, y),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    1
                )

    # Afficher la vidéo
    cv2.imshow("Hand Detection - 21 points", frame)

    # Quitter avec q
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()