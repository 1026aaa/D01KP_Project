# -*- coding: utf-8 -*-
import time
import numpy as np

class D01KP_Solver:
    """D{0-1}背包问题求解器"""
    
    def __init__(self, data):
        self.data = data
        self.item_sets = self._convert_to_item_sets()
    
    def _convert_to_item_sets(self):
        """将DataFrame转换为项集列表"""
        item_sets = []
        for _, row in self.data.iterrows():
            item1 = (row['item1_weight'], row['item1_value'])
            item2 = (row['item2_weight'], row['item2_value'])
            item3 = (row['item3_weight'], row['item3_value'])
            item_sets.append([item1, item2, item3])
        return item_sets
    
    def solve(self, capacity):
        """
        动态规划求解D{0-1}KP
        :param capacity: 背包容量
        :return: 结果字典
        """
        # 核心修复：强制转换容量为整数，避免索引类型错误
        capacity = int(capacity)
        start_time = time.time()
        n = len(self.item_sets)
        
        # 初始化dp和choice数组（确保维度为整数）
        dp = np.zeros((n + 1, capacity + 1), dtype=int)
        choice = np.zeros((n + 1, capacity + 1), dtype=int)
        
        for i in range(1, n + 1):
            item_set = self.item_sets[i - 1]
            for j in range(1, capacity + 1):
                dp[i][j] = dp[i - 1][j]
                choice[i][j] = 0
                for item_idx in range(3):
                    w, v = item_set[item_idx]
                    # 确保重量为整数，避免浮点比较误差
                    w = int(w)
                    if w <= j and dp[i - 1][j - w] + v > dp[i][j]:
                        dp[i][j] = dp[i - 1][j - w] + v
                        choice[i][j] = item_idx + 1
        
        # 回溯找选中物品（强制current_cap为整数）
        selected_items = []
        current_cap = int(capacity)
        for i in range(n, 0, -1):
            item_choice = choice[i][current_cap]
            if item_choice != 0:
                w, v = self.item_sets[i - 1][item_choice - 1]
                w = int(w)
                selected_items.append({
                    'item_set_id': i - 1,
                    'item_idx': item_choice,
                    'weight': w,
                    'value': v
                })
                current_cap = int(current_cap - w)
        
        time_cost = time.time() - start_time
        return {
            'capacity': capacity,
            'max_value': dp[n][capacity],
            'time_cost': time_cost,
            'selected_items': selected_items
        }