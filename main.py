from playsound import playsound 
import cv2
import time
from ultralytics import YOLO
import argparse
import os

# ------------------- ARGUMENT PARSER -------------------
parser = argparse.ArgumentParser()
parser.add_argument("--source", type=str, default="0", help="Source: 0 for webcam, or path to video")
parser.add_argument("--conf", type=float, default=0.6, help="Confidence threshold")
parser.add_argument("--skip", type=int, default=1, help="Skip frames for speed")
args = parser.parse_args()

# ------------------- LOAD MODEL -------------------
print("🔄 Loading YOLOv8 model...")
model = YOLO("yolov8m.pt")
print("✅ Model loaded")

# ------------------- CAMERA INIT -------------------
if args.source.isdigit():
    cap = cv2.VideoCapture(int(args.source), cv2.CAP_DSHOW)
else:
    cap = cv2.VideoCapture(args.source)

if not cap.isOpened():
    print("❌ Camera/Video not opened")
    exit()

frame_count = 0
unattended_start = None  # track when bag first appeared

# ------------------- MAIN LOOP -------------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1
    if frame_count % args.skip != 0:
        continue

    # 🔍 Detect persons + bags
    results = model(frame, conf=args.conf, classes=[0, 24, 26])  # 0=person, 24=backpack, 26=suitcase
    annotated_frame = results[0].plot()

    # ------------------ DETECTION LOGIC ------------------
    names = results[0].names
    detected_classes = [names[int(cls)] for cls in results[0].boxes.cls]

    person_detected = "person" in detected_classes
    bag_detected = any(cls in detected_classes for cls in ["backpack", "suitcase"])

    if bag_detected and not person_detected:
        if unattended_start is None:
            unattended_start = time.time()
        elif time.time() - unattended_start > 5:  # 5 seconds unattended
            ts = int(time.time())
            filename = f"alerts/unattended_{ts}.jpg"
            cv2.imwrite(filename, annotated_frame)
            print(f"🚨 ALERT: Unattended bag detected! Saved {filename}")

            # 🔊 Play sound
            try:
                playsound("alert.mp3")
            except Exception as e:
                print(f"❌ Sound play failed: {e}")

            unattended_start = None  # reset after alert
    else:
        unattended_start = None

    # ------------------------------------------------------

    cv2.imshow("🔍 Live Detection", annotated_frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
print("👋 Done.")








