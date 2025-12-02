import rclpy
import random
import math
import struct
import time
from rclpy.node import Node

from sensor_msgs.msg import PointCloud2, PointField

NUM_POINTS = 500_000
TIMEOUT = 30    # Time to run in seconds

class PCL_Publisher(Node):

    def __init__(self):
        super().__init__('pcl_publisher')
        self.publisher_ = self.create_publisher(PointCloud2, 'pointcloud', 10)
        timer_period = 0.1  # 10 hz
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.timer.cancel()
        self.start_time = 0
        self.count = 0

        self.init_msg()

    def init_msg(self):
        self.msgs = []
        
        for j in range(10):
            msg =PointCloud2()

            msg.header.frame_id = 'pointcloud'
            msg.height = 1
            msg.fields = [
                PointField(
                    name='x',
                    offset=0,
                    datatype=PointField.FLOAT32,
                    count=1
                ),
                PointField(
                    name='y',
                    offset=4,
                    datatype=PointField.FLOAT32,
                    count=1
                ),
                PointField(
                    name='z',
                    offset=8,
                    datatype=PointField.FLOAT32,
                    count=1
                )
            ]
            msg.point_step = 12

            data = []

            for i in range(NUM_POINTS):
                rad = random.gauss(10, 0.5)
                phi = random.uniform(math.pi, -math.pi)
                theta = random.uniform(0, math.pi)

                x = rad * math.sin(theta) * math.cos(phi)
                y = rad * math.sin(theta) * math.sin(phi)
                z = rad * math.cos(theta)

                data += list(bytearray(struct.pack("f", x)))
                data += list(bytearray(struct.pack("f", y)))
                data += list(bytearray(struct.pack("f", z)))

                if i % int(NUM_POINTS/100) == 0:
                    self.get_logger().info(f"Percent Done: {i/int(NUM_POINTS/100):.2f}%")

            msg.data = data
            msg.width = NUM_POINTS

            self.get_logger().info(f"Msg: {j+1} done")

            self.msgs.append(msg)


        # Get the starting time and start the clock
        self.start_time = time.time()
        self.timer.reset()


    def timer_callback(self):
        
        if (self.start_time + TIMEOUT) < time.time():
            self.timer.cancel()

        # Generate random points in ~10m sphere

        i = self.count % 10

        # self.get_logger().info(f"Publishing {i}")

        self.publisher_.publish(self.msgs[i])
        self.count += 1
        self.get_logger().info(f"{self.count}")


def main(args=None):
    rclpy.init(args=args)

    pcl_publisher = PCL_Publisher()

    rclpy.spin(pcl_publisher)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    pcl_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()