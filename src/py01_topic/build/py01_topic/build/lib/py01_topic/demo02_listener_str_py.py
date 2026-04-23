import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class listener(Node):
    def __init__(self):
        super().__init__("listener_node_py")
        self.get_logger().info("subscriber found(python)!")
        self.subscription = self.create_subscription(String,"chatter",self.do_cb,10)


    def do_cb(self,msg):
        self.get_logger().info("subscribe data:%s"%msg.data)

def main():
    rclpy.init()
    rclpy.spin(listener())
    rclpy.shutdown()

    
if __name__ == '__main__':
    main()