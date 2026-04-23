import rclpy
from rclpy.node import Node

# 3.自定义节点类
class ListenerStu(Node):
    def __init__(self):
        super().__init__("ListenerStu_node_py")

def main():
    # 2.初始化ROS2客户端
    rclpy.init()
    # 4.调用spin函数，并传入节点对象
    rclpy.spin(ListenerStu())
    # 5.资源释放
    rclpy.shutdown()

if __name__ == '__main__':
    main()