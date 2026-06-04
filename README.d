# ROS 2 Drone Flight Control System

This repository contains a standalone ROS 2 Humble package written in Python that implements a multi-node UAV flight control and monitoring system with WebSocket-based cockpit dashboard integration.

## ⚙️ Prerequisites

* Ubuntu 22.04 LTS (WSL 2)
* ROS 2 Humble Hawksbill
* Python 3.10+
* rosbridge_suite

## 🚀 How to Build and Run

1. Create a workspace directory and navigate to the `src` folder:

```bash
mkdir -p ~/sinro_multinode_ws/src
cd ~/sinro_multinode_ws/src
```

2. Clone this repository directly into the `src` folder:

```bash
git clone https://github.com/duadelhath22-creator/drone-core.git drone_core
```

3. Build and source the workspace:

```bash
cd ~/sinro_multinode_ws
colcon build --packages-select drone_core
source install/setup.bash
```

4. Launch the ROS 2 WebSocket bridge:

```bash
ros2 launch rosbridge_server rosbridge_websocket_launch.xml
```

5. Run the drone nodes:

```bash
ros2 run drone_core gps &
ros2 run drone_core barometer &
ros2 run drone_core lidar_altimeter &
ros2 run drone_core compass &
ros2 run drone_core esc_motors &
ros2 run drone_core gimbal &
ros2 run drone_core servo_drop &
ros2 run drone_core battery_health &
ros2 run drone_core flight_controller &
ros2 run drone_core failsafe &
```

6. Open the cockpit dashboard:

```text
Open cockpit.html in your web browser.
```

## 📊 Expected Output Logs

When all nodes are running simultaneously, the drone publishes flight telemetry data while the WebSocket bridge streams information to the cockpit dashboard.

**Terminal (GPS Node):**

```text
[INFO] [drone_gps]: Started.
[INFO] [drone_gps]: GPS Coordinates: 12.97185, 77.59431
[INFO] [drone_gps]: GPS Coordinates: 12.97142, 77.59478
```

**Terminal (Flight Controller):**

```text
[INFO] [flight_controller]: Flight Controller Active.
[INFO] [flight_controller]: Mode: ARMED
[INFO] [flight_controller]: Mode: RTL
```

**Web Cockpit Dashboard:**

```text
✓ GPS Position Monitoring
✓ Altitude Tracking
✓ Compass Heading Display
✓ Battery Health Monitoring
✓ Gimbal Position Monitoring
✓ Payload Release Status
✓ Flight Mode Controls
✓ Return-To-Launch Commands
✓ Emergency Failsafe Alerts
✓ Real-Time UAV Telemetry
```

