# industrial_description (ROS 2 Jazzy)

6-axis industrial pick-and-place arm ported from legacy ROS 1 `catkin` to `ament_cmake`, `ros2_control`, and MoveIt 2.

> **Status on macOS:** `UNVERIFIED_LOCALLY` (runtime build/Gazebo/`launch_testing` execute in Linux CI via `ros:jazzy`).

## Topics, Services & Actions (Explicit QoS)

| Interface | Name | Type | QoS |
|---|---|---|---|
| Topic (Pub) | `/robot_description` | `std_msgs/msg/String` | `RELIABLE`, `TRANSIENT_LOCAL`, depth `1` |
| Topic (Pub) | `/tf_static` | `tf2_msgs/msg/TFMessage` | `RELIABLE`, `TRANSIENT_LOCAL`, depth `100` |
| Topic (Pub) | `/joint_states` | `sensor_msgs/msg/JointState` | `RELIABLE`, `VOLATILE`, depth `10` |
| Topic (Sub) | `/clock` | `rosgraph_msgs/msg/Clock` | `BEST_EFFORT`, `VOLATILE`, depth `10` |
| Action | `/arm_controller/follow_joint_trajectory` | `control_msgs/action/FollowJointTrajectory` | `RELIABLE` (action default) |
| Topic (Cmd) | `/gripper_controller/commands` | `std_msgs/msg/Float64MultiArray` | `RELIABLE`, `VOLATILE`, depth `10` |

## Build & Launch (Linux / Docker `ros:jazzy`)

```bash
cd ~/ros2_ws
colcon build --packages-select industrial_description --symlink-install
source install/setup.bash
ros2 launch industrial_description bringup.launch.py use_sim_time:=true
colcon test --packages-select industrial_description && colcon test-result --verbose
```
