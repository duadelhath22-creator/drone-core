import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ServoDropNode(Node):
    def __init__(self):
        super().__init__('drone_servo_drop')
        self.create_subscription(String, '/drone/payload_release', self.cmd_cb, 10)
        self.pub = self.create_publisher(String, '/drone/payload_status', 10)

    def cmd_cb(self, msg):
        out = String()
        if msg.data == "RELEASE":
            self.get_logger().warn("Actuator Release: Dropping package cargo!")
            out.data = "DROPPED"
        else:
            out.data = "SECURED"
        self.pub.publish(out)

def main():
    rclpy.init()
    rclpy.spin(ServoDropNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
