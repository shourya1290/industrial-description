# IDENTITY.md — industrial_description: 6-Axis Pick-and-Place Line

- **Scenario:** ROS 2 Jazzy `ament_cmake` 6-axis industrial pick-and-place arm with `ros2_control` position/trajectory controllers, MoveIt 2 planning, and RViz2 digital twin.
- **Standards:** ROS 2 Jazzy REP-103/105, `ros2_control`, MoveIt 2 SRDF, explicit QoS (`TRANSIENT_LOCAL` / `VOLATILE`).
- **KPIs:** Cycle time (`s/pick`), joint limit violations (`0`), `/robot_description` & `/tf_static` QoS compliance (`launch_testing`).
- **Visual Identity:** Brushed silver STL assembly rendered in RViz2 (`rviz/industrial.rviz`) over `world` fixed frame.
- **Showpiece Script:** `ros2 launch industrial_description bringup.launch.py use_sim_time:=true` (Linux CI: `ros2-jazzy-ci.yml`).
- **Validation Dataset:** `~/jarvis-os/tests/test_ros2_workspace_integrity.py` + `test/test_industrial_launch.py` (`UNVERIFIED_LOCALLY` on macOS).
