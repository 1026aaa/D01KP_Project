# -*- coding: utf-8 -*-
import pandas as pd
import os

# 常量定义
DATA_COLUMNS = ['item_set_id', 'item1_weight', 'item1_value', 
                'item2_weight', 'item2_value', 'item3_weight', 'item3_value']
EXPORT_DIR = 'output_results/'

# 创建导出目录
if not os.path.exists(EXPORT_DIR):
    os.makedirs(EXPORT_DIR)

def read_d01kp_data(file_path):
    """
    读取D{0-1}KP数据集文件
    :param file_path: 数据文件路径（txt格式）
    :return: DataFrame，包含项集ID、各物品重量/价值
    """
    try:
        data = pd.read_csv(
            file_path,
            sep='\s+',
            header=None,
            names=DATA_COLUMNS
        )
        if data.isnull().any().any():
            raise ValueError("数据文件包含空值，请检查！")
        return data
    except FileNotFoundError:
        raise FileNotFoundError(f"未找到数据文件：{file_path}")
    except Exception as e:
        raise Exception(f"读取数据失败：{str(e)}")

def sort_by_item3_ratio(data):
    """
    按项集第三项的价值:重量比非递增排序
    :param data: 原始数据DataFrame
    :return: 排序后的DataFrame
    """
    data['item3_ratio'] = data['item3_value'] / data['item3_weight'].replace(0, 1e-6)
    sorted_data = data.sort_values(by='item3_ratio', ascending=False)
    return sorted_data

def export_result(result_dict, export_type='txt'):
    """
    导出最优解结果到文件
    :param result_dict: 结果字典
    :param export_type: 'txt' 或 'excel'
    :return: 导出文件路径
    """
    file_name = f"d01kp_result_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}"
    file_path = os.path.join(EXPORT_DIR, f"{file_name}.{export_type}")
    
    if export_type == 'txt':
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write("D{0-1}背包问题最优解结果\n".center(50, '-'))
            f.write(f"背包容量：{result_dict['capacity']}\n")
            f.write(f"最大价值：{result_dict['max_value']}\n")
            f.write(f"求解耗时：{result_dict['time_cost']:.6f}秒\n")
            f.write(f"选中项集及物品：{result_dict['selected_items']}\n")
    elif export_type == 'excel':
        pd.DataFrame([result_dict]).to_excel(file_path, index=False, engine='openpyxl')
    else:
        raise ValueError("仅支持'txt'和'excel'导出类型")
    return file_path