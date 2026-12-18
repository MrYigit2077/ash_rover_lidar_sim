#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.qos import HistoryPolicy, QoSProfile, ReliabilityPolicy, qos_profile_sensor_data
from sensor_msgs.msg import Imu


class ImuCovarianceRelay(Node):
    def __init__(self):
        super().__init__('imu_covariance_relay')
        self.declare_parameter('orientation_variance', 1e-4)  # (0.01 rad)^2
        self.declare_parameter('input_topic', '/imu_raw')
        self.declare_parameter('output_topic', '/imu')

        var = float(self.get_parameter('orientation_variance').value)
        in_topic = self.get_parameter('input_topic').value
        out_topic = self.get_parameter('output_topic').value

        self.ori_cov = [
            var, 0.0, 0.0,
            0.0, var, 0.0,
            0.0, 0.0, var,
        ]

        # RELIABLE QoS hem RELIABLE hem BEST_EFFORT abonelerle uyumludur
        pub_qos = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            history=HistoryPolicy.KEEP_LAST,
            depth=10,
        )

        self.pub = self.create_publisher(Imu, out_topic, pub_qos)
        self.sub = self.create_subscription(
            Imu, in_topic, self.callback, qos_profile_sensor_data
        )

    def callback(self, msg: Imu):
        if all(v == 0.0 for v in msg.orientation_covariance):
            msg.orientation_covariance = self.ori_cov
        self.pub.publish(msg)


def main():
    rclpy.init()
    node = ImuCovarianceRelay()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
