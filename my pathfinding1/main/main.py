import sys
sys.path.append('.')
import numpy as np
from moudles.linear import transformer

class LowAltitude:
    def __init__(self, startpoint, endpoint):
        """
        初始化低空飞行规划对象
        
        参数:
        startpoint: 起始点坐标 [经度, 纬度, 高度]
        endpoint: 终点坐标 [经度, 纬度, 高度]
        """
        self.startpoint_gps = startpoint
        self.endpoint_gps = endpoint
        
        # 将GPS坐标转换为平面坐标
        self.startpoint = transformer.gps2txt(startpoint[0], startpoint[1], startpoint[2])
        self.endpoint = transformer.gps2txt(endpoint[0], endpoint[1], endpoint[2])
    
    def fullplan(self):
        """
        生成完整的飞行路径
        
        返回:
        path: 从起点到终点的路径列表
        """
        path = [self.startpoint, self.endpoint]
        return path

# 使用示例
if __name__ == "__main__":
    # 调用无人机输入开始坐标,结束坐标
    startpoint = [117.120049, 31.835725, 100]
    endpoint = [117.122164, 31.837526, 120]
    
    # 创建低空飞行规划对象
    flight_plan = LowAltitude(startpoint, endpoint)
    
    # 生成完整路径
    path = flight_plan.fullplan()
    
    print("startpoint:", flight_plan.startpoint)
    print("endpoint:", flight_plan.endpoint)
    print("path:", path)