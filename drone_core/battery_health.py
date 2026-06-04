import rclpy, random
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

class BatteryHealthNode(Node):
    def __init__(self):
        super().__init__('drone_battery_health')
        self.pub = self.create_publisher(Float32MultiArray, '/drone/power_status', 10)
        self.create_timer(1.0, self.timer_cb)
        self.percentage = 100.0

    def timer_cb(self):
        self.percentage -= random.uniform(0.1, 0.4)
        self.percentage = max(0.0, self.percentage)
        msg = Float32MultiArray()
        msg.data = [self.percentage, 22.2 - (100.0 - self.percentage)*0.05, 15.4]
        self.pub.publish(msg)

def main():
    rclpy.init()
    rclpy.spin(BatteryHealthNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
