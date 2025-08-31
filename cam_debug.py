import cv2

cap = cv2.VideoCapture(2)


while True:
    ok, frame = cap.read()
    if not ok:
        print("⚠️ Camera read failed")
        break

    cv2.imshow("Test Camera", frame)

    # press q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
