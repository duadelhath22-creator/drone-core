import rclpy, random
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

class GpsNode(Node):
    def __init__(self):
        super().__init__('drone_gps')
        self.pub = self.create_publisher(Float32MultiArray, '/drone/gps_coords', 10)
        self.create_timer(1.0, self.timer_cb)

    def timer_cb(self):
        msg = Float32MultiArray()
        msg.data = [12.9716 + random.uniform(-0.0005, 0.0005), 77.5946 + random.uniform(-0.0005, 0.0005)]
        self.pub.publish(msg)

def main():
    rclpy.init()
    rclpy.spin(GpsNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
