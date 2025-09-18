import sys
sys.path.append('.')
import numpy as np
from moudles.linear import transformer
# 调用无人机输入开始坐标,结束坐标
startpoint = [117.120049, 31.835725, 100]
endpoint = [117.122164, 31.837526, 120]
startpoint = transformer.gps2txt(startpoint[0], startpoint[1], startpoint[2])
endpoint = transformer.gps2txt(endpoint[0], endpoint[1], endpoint[2])
print("startpoint:",startpoint)
print("endpoint:",endpoint)
path = [startpoint,endpoint]