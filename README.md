# 🚦 Smart Traffic Light Control System (Adaptive AI)

![Project Status](https://img.shields.io/badge/Status-Completed-success)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![AI](https://img.shields.io/badge/AI-YOLOv8-orange)

## 📖 Abstract
Urban traffic congestion is a critical issue causing delays and increased emissions. Traditional traffic lights use fixed timers that do not adapt to real-time road conditions. This project implements an **Intelligent Traffic Management System** using **Computer Vision** and **Adaptive Algorithms**. By detecting vehicle density in real-time, the system dynamically adjusts signal timings to optimize traffic flow, reducing wait times and congestion.

## 🚀 Key Features
- **🧠 Adaptive Signal Control**: Automatically calculates the optimal "Green Light Duration" based on the number of vehicles in each lane.
- **👁️ Computer Vision Powered**: Utilizes **YOLOv8** (You Only Look Once) for high-speed, accurate detection of cars, trucks, buses, and motorcycles.
- **🎛️ Interactive Control Room**: A professional dashboard built with **Streamlit** offering:
    -   Live Video Feed with lane overlays and per-lane timers.
    -   Real-Time Traffic Density Charts.
    -   Dynamic Input Selection (Switch between traffic videos instantly).
    -   Adjustable System Parameters (Min/Max Green Time, Confidence Threshold).
- **📈 Visual Analytics**: Real-time display of "Vehicles per Lane" and "Current Signal Timer".

## 🛠️ Technology Stack
-   **Language**: Python
-   **Computer Vision**: Ultralytics YOLOv8, OpenCV
-   **Dashboard/UI**: Streamlit
-   **Data Processing**: NumPy

## 📂 Project Architecture
The system is designed with modularity in mind:

```mermaid
graph TD
    A[Video Input Source] -->|Frame| B["src/detector.py"]
    B -->|"Inference (YOLOv8)"| C["Vehicle Counting & Classification"]
    C -->|"Lane Counts"| D["src/controller.py"]
    D -->|"Density Data"| E["Adaptive Algorithm"]
    E -->|"Green Time"| F["Streamlit Dashboard"]
    F -->|Visualization| G[User Interface]
```

-   **`src/detector.py`**: Handles the neural network inference and mapping vehicles to lanes.
-   **`src/controller.py`**: Contains the logic to convert vehicle density into signal timing (seconds).
-   **`app.py`**: The main entry point, rendering the UI and coordinating the simulation loop.

## ⚙️ Installation & Setup

1.  **Prerequisites**:
    -   Python 3.8 or higher installed.

2.  **Clone/Download the Repository**:
    Ensure you have the project files in a local directory.

3.  **Install Dependencies**:
    Open your terminal in the project folder and run:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Application**:
    ```bash
    streamlit run app.py
    ```

## 🎮 How to Test
1.  The application will open in your default browser (usually `http://localhost:8501`).
2.  **Select a Video**: Use the sidebar dropdown to choose between different traffic scenarios (e.g., `Traffic.mp4`, `Traffic2.mp4`).
3.  **Observe Adaptability**:
    -   Notice that lanes with more cars get a longer Green Time (e.g., 40s).
    -   Lanes with fewer cars get the Minimum Green Time (e.g., 10s).
4.  **Adjust Settings**: Try changing the "Min Green Time" slider in the sidebar and watch the timers update instantly on the video feed.

## 🔮 Future Enhancements
-   **Emergency Vehicle Priority (EVP)**: Automatic detection of ambulances to provide an immediate green corridor.
-   **Deep Reinforcement Learning (RL)**: Replacing the rule-based adaptive controller with a Q-Learning agent for long-term optimization.
-   **Multi-Intersection Network**: Coordinating signals across multiple junctions.

---
**Developed for Final Major Project Submission.**
