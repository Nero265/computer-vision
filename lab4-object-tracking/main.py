from collections import defaultdict, deque
import cv2
from ultralytics import YOLO

VIDEO = "cars.mp4"
MODEL = "yolo26s.pt"

CAR_CLASSES = [2, 5, 7] # COCO: car, bus, truck
WINDOW = 15
MIN_MOVE = 6 # minimal shift in pixels that counts as movement

model = YOLO(MODEL)
cap = cv2.VideoCapture(VIDEO)

history = defaultdict(lambda: deque(maxlen=WINDOW))
direction = {}

def get_direction(ys):
    """Smer iz pomeraja y koordinate: y raste = ka dnu slike = ka kameri"""
    if len(ys) < WINDOW // 2:
        return None
    dy = ys[-1] - ys[0]
    if dy > MIN_MOVE:
        return "PREMA"
    if dy < -MIN_MOVE:
        return "OD"
    return None # stoji (guzva) -> zadrzimo prethodni smer

while cap.isOpened():
    ok, frame = cap.read()
    if not ok:
        break

    res = model.track(frame, persist=True, classes=CAR_CLASSES, tracker="bytetrack.yaml", conf=0.25, verbose=False)[0]

    if res.boxes is not None and res.boxes.id is not None:
        boxes = res.boxes.xyxy.cpu().numpy().astype(int)
        ids = res.boxes.id.int().cpu().tolist()

        for (x1,y1,x2,y2), tid in zip(boxes, ids):
            history[tid].append((y1+y2) / 2)

            d = get_direction(history[tid])
            if d is not None:
                direction[tid] = d
            label = direction.get(tid, "?")

            color = (0, 255, 0) if label == "PREMA" else \
                    (0, 0, 255) if label == "OD" else (200,200,200)
            cv2.rectangle(frame, (x1, y2), (x2, y2), color, 2)
            cv2.putText(frame, f"{label}", (x1, max(y1 - 6, 15)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    cv2.imshow("Car tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()