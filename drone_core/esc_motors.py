import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

class EscMotorsNode(Node):
    def __init__(self):
        super().__init__('drone_esc_motors')
        self.create_subscription(Float32MultiArray, '/drone/esc_throttle', self.throttle_cb, 10)

    def throttle_cb(self, msg):
        self.get_logger().info(f"ESCs: M1={msg.data[0]:.1f}% | M2={msg.data[1]:.1f}% | M3={msg.data[2]:.1f}% | M4={msg.data[3]:.1f}%")

def main():
    rclpy.init()
    rclpy.spin(EscMotorsNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
