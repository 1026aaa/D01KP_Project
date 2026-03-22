# -*- coding: utf-8 -*-
import matplotlib.pyplot as plt

# 解决中文乱码问题
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

def plot_scatter(data, save_path=None):
    """
    绘制D{0-1}KP数据的重量-价值散点图
    :param data: 数据DataFrame
    :param save_path: 保存路径（None则显示）
    """
    weights = []
    values = []
    for _, row in data.iterrows():
        weights.extend([row['item1_weight'], row['item2_weight'], row['item3_weight']])
        values.extend([row['item1_value'], row['item2_value'], row['item3_value']])
    
    plt.figure(figsize=(10, 6))
    plt.scatter(weights, values, color='blue', alpha=0.7)
    plt.title('D{0-1}KP数据重量-价值散点图', fontsize=14)
    plt.xlabel('重量', fontsize=12)
    plt.ylabel('价值', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.5)
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()
    plt.close()