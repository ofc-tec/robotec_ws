# Robotino ROS 2 Workspace

Minimal ROS 2 workspace for Robotino experiments with Webots simulation, vision services, navigation, and receptionist behavior-tree demos.

## Build

```bash
cd ~/robotino_ros2_ws
colcon build
source install/setup.bash
```

Source the workspace in every new terminal:

```bash
source ~/robotino_ros2_ws/install/setup.bash
```

## Webots Simulation

Launch the basic Robotino Webots simulation:

```bash
ros2 launch robotino_webots robotino_min.launch.py
```

This starts Webots, the Robotino controller, robot state publisher, and required static transforms.

## Vision Stack

Run vision separately when the simulator or camera source is already running:

```bash
ros2 launch robotino_webots vision.launch.py image_topic:=/image_raw depth_topic:=/kinect_sim/depth/image_raw depth_info_topic:=/kinect_sim/depth/camera_info
```

Useful services and nodes include:

- `/yolo_detect` from `yolo_server`
- `/face_recog` and `/face_train` from `face_recog_service_node`
- `/pose_detect` from `pose_service_node`

The `vision.launch.py` file does not start Webots by itself.

## Full Robotino Launch

For the combined simulated robot, navigation, vision, and audio stack:

```bash
ros2 launch robotino_webots robotino.launch.py image_topic:=/image_raw depth_topic:=/kinect_sim/depth/image_raw depth_info_topic:=/kinect_sim/depth/camera_info
```

## Receptionist Demo

1. Start the simulator or full Robotino launch.
2. Start a camera source if using a real USB camera:

```bash
ros2 run usb_cam usb_cam_node_exe
```

3. Start the behavior tree:

```bash
ros2 launch robotino_bts bt_task.launch.py
```

## Quick Checks

Check velocity command wiring:

```bash
ros2 topic pub -1 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}, angular: {z: 0.0}}"
```

Inspect available topics:

```bash
ros2 topic list
```

