import streamlit as st
import cv2
import numpy as np
import time
import os
from src.detector import VehicleDetector
from src.controller import TrafficSignalController

# Page Config
st.set_page_config(layout="wide", page_title="Smart Traffic Control AI")

st.title("🚦 Smart Traffic Light Control System")
st.markdown("**AI-Powered Adaptive Traffic Management** | Final Major Project")

# Sidebar - Settings
st.sidebar.header("Control Room Settings")

# Video Selector
video_files = [f for f in os.listdir(".") if f.endswith(".mp4")]
selected_video = st.sidebar.selectbox("Select Traffic Video", video_files, index=0 if video_files else None)

min_green = st.sidebar.slider("Min Green Time (s)", 5, 30, 10, help="Minimum duration for green light")
max_green = st.sidebar.slider("Max Green Time (s)", 30, 120, 60, help="Maximum duration for green light")
confidence = st.sidebar.slider("Detection Confidence", 0.0, 1.0, 0.3)

# Initialize Modules
# Cache detector to avoid reloading model on every rerun (not strictly needed for loop but good practice)
@st.cache_resource
def load_detector():
    return VehicleDetector("yolov8n.pt")

detector = load_detector()
controller = TrafficSignalController(min_time=min_green, max_time=max_green)

# Layout
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Live Traffic Feed")
    video_placeholder = st.empty()

with col2:
    st.subheader("Real-Time Analytics")
    metric_total = st.empty()
    metric_timer = st.empty()
    
    st.markdown("---")
    st.write("### Traffic Density (Vehicles per Lane)")
    chart_placeholder = st.empty()
    
    st.markdown("### Signal Status")
    signal_status = st.empty()

# Run Button
run_simulation = st.checkbox("Start Simulation", value=True)

def visualize_signal(green_time):
    # Simple text status visualization
    return f"🟢 GREEN LIGHT | Duration: {green_time}s"

if run_simulation:
    if selected_video:
        cap = cv2.VideoCapture(selected_video)
    else:
        st.error("No MP4 video files found in the current directory.")
        st.stop()
    
    if not cap.isOpened():
        st.error("Error: Could not open video file 'Traffic.mp4'. Please check the file path.")
    else:
        # Loop mainly for processing
        while cap.isOpened() and run_simulation:
            ret, frame = cap.read()
            if not ret:
                # Restart video if it ends
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                continue

            # Resize for performance and consistent GUI
            frame = cv2.resize(frame, (640, 360))

            # 1. Detect
            processed_frame, lane_counts = detector.process_frame(frame)
            
            # 2. Control Logic
            total_vehicles = sum(lane_counts)
            suggested_green_time = controller.calculate_green_time(total_vehicles)

            # 3. Update UI (Draw Text on Frame)
            for i, lane_count in enumerate(lane_counts):
                # Calculate green time for this lane index
                lane_green_time = controller.calculate_green_time(lane_count)
                
                # Get lane coordinates from detector
                if i < len(detector.lanes):
                    lane_coords = detector.lanes[i]
                    # lane_coords is ((x1, 0), (x2, h))
                    mid_x = (lane_coords[0][0] + lane_coords[1][0]) // 2
                    
                    # Draw "Count"
                    cv2.putText(processed_frame, f"Count: {lane_count}", (mid_x - 40, 50), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                    
                    # Draw "Green Time" below it
                    # Color code: Green if it has cars, Red if 0? Or just White.
                    color = (0, 255, 0) if lane_green_time > controller.min_time else (200, 200, 200)
                    cv2.putText(processed_frame, f"Time: {lane_green_time}s", (mid_x - 50, 80), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

            # Convert BGR to RGB for Streamlit
            frame_rgb = cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB)
            video_placeholder.image(frame_rgb, channels="RGB", width="stretch")

            # Metrics
            metric_total.metric("Total Vehicles Detected", total_vehicles)
            metric_timer.metric("Adaptive Green Time", f"{suggested_green_time} s", delta_color="normal")
            
            # Chart
            chart_data = {"Lane": [f"Lane {i+1}" for i in range(len(lane_counts))], "Count": lane_counts}
            chart_placeholder.bar_chart(chart_data, x="Lane", y="Count")

            # Signal Status
            # Dynamic coloring based on load?
            # For now just text
            if total_vehicles > 20:
                signal_status.error(f"🔴 Heavy Traffic! Max Green Time: {suggested_green_time}s")
            elif total_vehicles > 10:
                signal_status.warning(f"🟡 Moderate Traffic. Green Time: {suggested_green_time}s")
            else:
                signal_status.success(f"🟢 Light Traffic. Green Time: {suggested_green_time}s")

            # Simulation Speed Control
            # time.sleep(0.01) 

    cap.release()
else:
    st.info("Simulation Paused. Check the box above to start.")
