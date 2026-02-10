from ultralytics import YOLO
import cv2

model = YOLO("best.pt")

video_path = "test_videos/sample.mp4"
cap = cv2.VideoCapture(video_path)

fps = cap.get(cv2.CAP_PROP_FPS)
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

out = cv2.VideoWriter(
    "output_normal_speed.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (w, h)
)

unique_potatoes = set()

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    results = model.track(
        frame,
        persist=True,
        conf=0.4,
        tracker="botsort.yaml"
    )

    if results[0].boxes.id is not None:
        ids = results[0].boxes.id.cpu().numpy().astype(int)
        unique_potatoes.update(ids)

    annotated = results[0].plot()
    cv2.putText(
        annotated,
        f"Total Potatoes: {len(unique_potatoes)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    out.write(annotated)

cap.release()
out.release()

print("FINAL TOTAL POTATOES:", len(unique_potatoes))
