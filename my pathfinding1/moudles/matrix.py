import numpy as np

# 假设TXT文件名为 'points.txt'，你可以根据需要修改文件名
filename = "F:/my pathfinding/Data_txt/Tile_+005_+020_L19_00000t3.txt"

# 步骤1: 读取TXT文件
# 假设文件每行是x y z，用空格分隔，无标题
points = np.loadtxt(filename)

# 步骤2: 每行x,y,z取整
points = np.round(points).astype(int)

# 步骤3: 转换为矩阵
x_min = np.min(points[:, 0])
y_min = np.min(points[:, 1])
z_min = np.min(points[:, 2])
x_max = np.max(points[:, 0])
y_max = np.max(points[:, 1])
z_max = np.max(points[:, 2])
points[:, 0] -= x_min  # Shift x coordinates
points[:, 1] -= y_min  # Shift y coordinates
points[:, 2] -= z_min  # Shift y coordinates

# Print offset values


dx=x_max - x_min + 1
dy=y_max - y_min + 1
dz=z_max - z_min + 1

print(f"X offset (x_min): {x_min}")
print(f"Y offset (y_min): {y_min}")
print(f"Z offset (z_min): {z_min}")

# 初始化一个全1的3D矩阵，大小(71,71,34)

matrix = np.ones((dx, dy, dz), dtype=np.int8)

# 将取整后的点设置为0（障碍）
# 注意：假设所有取整后的坐标在0-70 for x,y 和0-33 for z范围内，如果超出会报错
matrix[points[:, 0], points[:, 1], points[:, 2]] = 0

# 可选：保存矩阵到文件，例如npy格式
np.save('matrix.npy', matrix)