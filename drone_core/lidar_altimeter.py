import rclpy, random
from rclpy.node import Node
from std_msgs.msg import Float32

class LidarAltimeterNode(Node):
    def __init__(self):
        super().__init__('drone_lidar_altimeter')
        self.pub = self.create_publisher(Float32, '/drone/ground_clearance', 10)
        self.create_timer(0.5, self.timer_cb)

    def timer_cb(self):
        msg = Float32()
        msg.data = random.uniform(0.1, 50.0)
        self.pub.publish(msg)

def main():
    rclpy.init()
    rclpy.spin(LidarAltimeterNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
