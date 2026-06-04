import rclpy, random
from rclpy.node import Node
from std_msgs.msg import Float32

class BarometerNode(Node):
    def __init__(self):
        super().__init__('drone_barometer')
        self.pub = self.create_publisher(Float32, '/drone/altitude', 10)
        self.create_timer(0.5, self.timer_cb)
        self.alt = 0.0

    def timer_cb(self):
        self.alt += random.uniform(-0.5, 0.8)
        self.alt = max(0.0, min(self.alt, 120.0))
        msg = Float32(); msg.data = self.alt
        self.pub.publish(msg)

def main():
    rclpy.init()
    rclpy.spin(BarometerNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
