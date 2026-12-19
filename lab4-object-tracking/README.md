# Lab 4 - Object Tracking

Tracks cars in a street video and labels each one with its direction of movement:

- **PREMA** - moving towards the camera
- **OD** - moving away from the camera

## How it works

1. A YOLO model with the ByteTrack tracker (via Ultralytics) detects and tracks cars, buses and trucks and gives each one a persistent ID.
2. For every ID, the vertical position of the bounding box center is stored for the last 15 frames.
3. The camera looks down the road, so a vehicle that moves down in the image (y increases) is coming towards the camera, and one that moves up (y decreases) is going away.
4. If the movement is too small (e.g. traffic jam), the last known direction is kept, so the label does not flicker.

The label is drawn on the bounding box (green for PREMA, red for OD).

## Run

Add these two files next to `main.py` (not included in the repo):

- `cars.mp4` - input video
- `yolo26s.pt` - YOLO weights from the course

```
python main.py
```

Press `q` to quit.

## Result

![Result](result.png)
