import rclpy
from rclpy.node import Node
from base_interfaces_demo.msg import Student
# 3.自定义节点类
class ListenerStu(Node):
    def __init__(self):
        super().__init__("ListenerStu_node_py")
        self.subscription = self.create_subscription(Student,"chatter_stu",self.do_cb,10)
    def do_cb(self,stu):
            self.get_logger().info("subscribe stu informations:name = %s,age = %d.height = %.2f"%(stu.name,stu.age,stu.height))

def main():
    # 2.初始化ROS2客户端
    rclpy.init()
    # 4.调用spin函数，并传入节点对象
    rclpy.spin(ListenerStu())
    # 5.资源释放
    rclpy.shutdown()

if __name__ == '__main__':
    main()