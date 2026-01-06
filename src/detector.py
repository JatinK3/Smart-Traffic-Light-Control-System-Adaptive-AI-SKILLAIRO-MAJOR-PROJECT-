from ultralytics import YOLO
import cv2
import numpy as np

class VehicleDetector:
    def __init__(self, model_path="yolov8n.pt"):
        self.model = YOLO(model_path)
        # COCO Classes: 2=car, 3=motorcycle, 5=bus, 7=truck
        self.VEHICLE_CLASSES = [2, 3, 5, 7]
        self.lanes = []

    def set_lanes(self, frame_width, frame_height, num_lanes=4):
        """
        Divide the frame width horizontally into equal lanes.
        """
        lane_width = frame_width // num_lanes
        self.lanes = []
        for i in range(num_lanes):
            x1 = i * lane_width
            x2 = (i + 1) * lane_width
            # Store lane as top-left / bottom-right coords for drawing
            self.lanes.append(((x1, 0), (x2, frame_height)))

    def process_frame(self, frame):
        """
        Detect vehicles, count them in each lane, and annotate the frame.
        """
        if not self.lanes:
            h, w, _ = frame.shape
            self.set_lanes(w, h)

        lane_counts = [0] * len(self.lanes)
        
        # Run YOLO inference
        results = self.model(frame, stream=True, verbose=False) # verbose=False to reduce log clutter

        frame_out = frame.copy()

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                if cls in self.VEHICLE_CLASSES:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cx = (x1 + x2) // 2
                    cy = (y1 + y2) // 2

                    # Check which lane the vehicle center is in
                    for i, lane in enumerate(self.lanes):
                        # lane: ((x1, 0), (x2, h))
                        lane_x_start = lane[0][0]
                        lane_x_end = lane[1][0]
                        
                        if lane_x_start <= cx < lane_x_end:
                            lane_counts[i] += 1
                            break # A vehicle can only be in one lane (simplification)

                    # Draw bounding box
                    # Color based on class? let's stick to Green for now
                    cv2.rectangle(frame_out, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    
                    # Optional: Add label
                    # label = f"{self.model.names[cls]}"
                    # cv2.putText(frame_out, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Draw Lanes on frame
        for i, lane in enumerate(self.lanes):
            # Draw semi-transparent overlay or just lines? Lines are clearer for now.
            cv2.line(frame_out, (lane[0][0], 0), (lane[0][0], frame.shape[0]), (255, 0, 0), 2)
            cv2.line(frame_out, (lane[1][0], 0), (lane[1][0], frame.shape[0]), (255, 0, 0), 2)
            
            # Display Count for Lane (Handled in app.py now)
            mid_x = (lane[0][0] + lane[1][0]) // 2

        return frame_out, lane_counts
