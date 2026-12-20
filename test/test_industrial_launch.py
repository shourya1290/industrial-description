"""launch_testing integration test verifying /robot_description and /tf_static QoS."""

import time
import unittest

import launch
import launch_testing
import launch_testing.actions
import pytest
import rclpy
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare
from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy
from std_msgs.msg import String
from tf2_msgs.msg import TFMessage


@pytest.mark.launch_test
def generate_test_description():
    pkg = FindPackageShare("industrial_description")
    robot_description = ParameterValue(
        Command(["xacro ", PathJoinSubstitution([pkg, "urdf", "industrial.urdf.xacro"]), " use_sim:=false"]),
        value_type=str,
    )
    rsp = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[{"robot_description": robot_description, "use_sim_time": False}],
        output="screen",
    )
    return (
        launch.LaunchDescription([rsp, launch_testing.actions.ReadyToTest()]),
        {"rsp": rsp},
    )


class TestIndustrialLaunch(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        rclpy.init()

    @classmethod
    def tearDownClass(cls) -> None:
        rclpy.shutdown()

    def test_robot_description_and_tf_static_transient_local(self) -> None:
        node = rclpy.create_node("test_industrial_launch_listener")
        try:
            qos = QoSProfile(
                depth=1,
                reliability=ReliabilityPolicy.RELIABLE,
                durability=DurabilityPolicy.TRANSIENT_LOCAL,
            )
            desc_msgs: list[String] = []
            tf_msgs: list[TFMessage] = []
            node.create_subscription(String, "/robot_description", desc_msgs.append, qos)
            node.create_subscription(TFMessage, "/tf_static", tf_msgs.append, qos)

            deadline = time.monotonic() + 10.0
            while time.monotonic() < deadline and (not desc_msgs or not tf_msgs):
                rclpy.spin_once(node, timeout_sec=0.1)

            self.assertTrue(desc_msgs, "Did not receive /robot_description with TRANSIENT_LOCAL QoS")
            self.assertIn("industrial_pick_place", desc_msgs[0].data)
            self.assertTrue(tf_msgs, "Did not receive /tf_static with TRANSIENT_LOCAL QoS")
        finally:
            node.destroy_node()
