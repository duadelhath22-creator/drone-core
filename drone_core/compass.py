import rclpy, random
from rclpy.node import Node
from std_msgs.msg import Float32

class CompassNode(Node):
    def __init__(self):
        super().__init__('drone_compass')
        self.pub = self.create_publisher(Float32, '/drone/heading', 10)
        self.create_timer(1.0, self.timer_cb)
        self.heading = 0.0

    def timer_cb(self):
        self.heading = (self.heading + random.uniform(-10.0, 10.0)) % 360.0
        msg = Float32(); msg.data = self.heading
        self.pub.publish(msg)

def main():
    rclpy.init()
    rclpy.spin(CompassNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
