import cv2

# Ouvrir la webcam

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Erreur de cam")
        break

    # Afficher l'image
    cv2.imshow("Camera Test", frame)

    #quitter avec la touche q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()