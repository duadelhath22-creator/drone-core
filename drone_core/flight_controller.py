import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32MultiArray, Float32

class FlightControllerNode(Node):
    def __init__(self):
        super().__init__('drone_flight_controller')
        self.declare_parameter('target_altitude', 15.0)
        self.create_subscription(String, '/drone/cmd_mode', self.mode_cb, 10)
        self.pub_throttle = self.create_publisher(Float32MultiArray, '/drone/esc_throttle', 10)
        self.pub_gimbal = self.create_publisher(Float32, '/drone/gimbal_angle', 10)
        self.mode = "DISARMED"
        self.create_timer(1.0, self.flight_loop)

    def mode_cb(self, msg):
        self.mode = msg.data
        self.get_logger().info(f"Flight State changed to: {self.mode}")

    def flight_loop(self):
        target_alt = self.get_parameter('target_altitude').value
        throttle_msg = Float32MultiArray()
        gimbal_msg = Float32()
        
        if self.mode == "ARMED" or self.mode == "AUTO":
            throttle_msg.data = [65.0, 65.0, 65.0, 65.0]
            gimbal_msg.data = -15.0
        elif self.mode == "RTL":
            throttle_msg.data = [55.0, 55.0, 55.0, 55.0]
            gimbal_msg.data = 0.0
        else:
            throttle_msg.data = [0.0, 0.0, 0.0, 0.0]
            gimbal_msg.data = 0.0
            
        self.pub_throttle.publish(throttle_msg)
        self.pub_gimbal.publish(gimbal_msg)

def main():
    rclpy.init()
    rclpy.spin(FlightControllerNode())
    rclpy.shutdown()

if __name__ == '__main__': main()
