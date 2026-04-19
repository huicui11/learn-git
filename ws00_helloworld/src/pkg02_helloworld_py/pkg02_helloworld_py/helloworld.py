import rclpy
from rclpy.node import Node

class HelloWorldNode(Node):
      def __init__(self):
          super().__init__("hello_node_py")
          self.get_logger().info("hello world!(python)")
         
def main():
    rclpy.init()
    node = HelloWorldNode()
    rclpy.spin(node)
    rclpy.shutdown()
    
if __name__ == '__main__':
    main()
