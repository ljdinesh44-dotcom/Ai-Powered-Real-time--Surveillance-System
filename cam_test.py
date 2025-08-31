import cv2

# 0 = default camera, try 1 or 2 if not working
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera not opened")
else:
    ok, frame = cap.read()
    if not ok:
        print("⚠️ Camera opened but no frame received")
    else:
        print("✅ Camera working! Frame size:", frame.shape)

cap.release()
