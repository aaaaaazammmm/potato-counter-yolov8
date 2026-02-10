from ultralytics import YOLO
import cv2

# Load trained model
model = YOLO("best.pt")

# Run inference on images
results = model("test_images")

# Show results and count potatoes
for r in results:
    count = len(r.boxes)
    print("🥔 Potatoes detected:", count)
    r.show()
