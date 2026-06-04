import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray, String

class FailsafeNode(Node):
    def __init__(self):
        super().__init__('drone_failsafe')
        self.create_subscription(Float32MultiArray, '/drone/power_status', self.power_cb, 10)
        self.pub = self.create_publisher(String, '/drone/failsafe', 10)

    def power_cb(self, msg):
        percentage = msg.data[0]
        failsafe_msg = String()
        if percentage < 15.0:
            self.get_logger().fatal("FAILSAFE: BATTERY TOO LOW! Emergency landing...")
            failsafe_msg.data = "LAND"
        else:
            failsafe_msg.data = "OK"
        self.pub.publish(failsafe_msg)

def main():
    rclpy.init()
    rclpy.spin(FailsafeNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
