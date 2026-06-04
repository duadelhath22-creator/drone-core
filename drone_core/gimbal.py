import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class GimbalNode(Node):
    def __init__(self):
        super().__init__('drone_gimbal')
        self.create_subscription(Float32, '/drone/gimbal_angle', self.angle_cb, 10)

    def angle_cb(self, msg):
        self.get_logger().info(f"Gimbal Camera stabiliser offset: {msg.data:.1f}°")

def main():
    rclpy.init()
    rclpy.spin(GimbalNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
