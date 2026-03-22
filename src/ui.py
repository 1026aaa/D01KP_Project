# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from data_handler import read_d01kp_data, sort_by_item3_ratio, export_result
from solver import D01KP_Solver
from plotter import plot_scatter

class D01KP_UI:
    """D{0-1}背包问题图形界面"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("D{0-1}背包问题求解器")
        self.root.geometry("800x600")
        self.data = None
        self.solve_result = None
        self._create_widgets()
    
    def _create_widgets(self):
        # 1. 文件选择区域
        frame_file = ttk.LabelFrame(self.root, text="数据文件操作")
        frame_file.pack(fill=tk.X, padx=10, pady=5)
        ttk.Label(frame_file, text="数据文件：").grid(row=0, column=0, padx=5, pady=5)
        self.file_path_var = tk.StringVar()
        ttk.Entry(frame_file, textvariable=self.file_path_var, width=50).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(frame_file, text="选择文件", command=self._select_file).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(frame_file, text="读取数据", command=self._read_data).grid(row=0, column=3, padx=5, pady=5)
        
        # 2. 数据处理区域
        frame_data = ttk.LabelFrame(self.root, text="数据处理")
        frame_data.pack(fill=tk.X, padx=10, pady=5)
        ttk.Button(frame_data, text="绘制散点图", command=self._plot_scatter).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(frame_data, text="按第三项比值排序", command=self._sort_data).grid(row=0, column=1, padx=5, pady=5)
        
        # 3. 求解区域
        frame_solve = ttk.LabelFrame(self.root, text="求解设置")
        frame_solve.pack(fill=tk.X, padx=10, pady=5)
        ttk.Label(frame_solve, text="背包容量：").grid(row=0, column=0, padx=5, pady=5)
        self.capacity_var = tk.StringVar(value="100")
        ttk.Entry(frame_solve, textvariable=self.capacity_var, width=20).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(frame_solve, text="求解最优解", command=self._solve).grid(row=0, column=2, padx=5, pady=5)
        
        # 4. 结果导出区域
        frame_export = ttk.LabelFrame(self.root, text="结果导出")
        frame_export.pack(fill=tk.X, padx=10, pady=5)
        ttk.Label(frame_export, text="导出类型：").grid(row=0, column=0, padx=5, pady=5)
        self.export_type_var = tk.StringVar(value="txt")
        ttk.Radiobutton(frame_export, text="TXT", variable=self.export_type_var, value="txt").grid(row=0, column=1, padx=5)
        ttk.Radiobutton(frame_export, text="Excel", variable=self.export_type_var, value="excel").grid(row=0, column=2, padx=5)
        ttk.Button(frame_export, text="导出结果", command=self._export_result).grid(row=0, column=3, padx=5, pady=5)
        
        # 5. 结果显示区域
        frame_result = ttk.LabelFrame(self.root, text="求解结果")
        frame_result.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.result_text = tk.Text(frame_result, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(frame_result, orient=tk.VERTICAL, command=self.result_text.yview)
        self.result_text.config(yscrollcommand=scrollbar.set)
        self.result_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def _select_file(self):
        file_path = filedialog.askopenfilename(title="选择D{0-1}KP数据文件", filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")])
        if file_path:
            self.file_path_var.set(file_path)
    
    def _read_data(self):
        file_path = self.file_path_var.get()
        if not file_path:
            messagebox.showwarning("警告", "请先选择数据文件！")
            return
        try:
            self.data = read_d01kp_data(file_path)
            self.result_text.insert(tk.END, f"✅ 成功读取数据，共{len(self.data)}个项集\n")
            self.result_text.see(tk.END)
        except Exception as e:
            messagebox.showerror("错误", f"读取数据失败：{str(e)}")
    
    def _plot_scatter(self):
        if self.data is None:
            messagebox.showwarning("警告", "请先读取数据！")
            return
        try:
            plot_scatter(self.data)
            self.result_text.insert(tk.END, "✅ 散点图已绘制并显示\n")
            self.result_text.see(tk.END)
        except Exception as e:
            messagebox.showerror("错误", f"绘制散点图失败：{str(e)}")
    
    def _sort_data(self):
        if self.data is None:
            messagebox.showwarning("警告", "请先读取数据！")
            return
        try:
            sorted_data = sort_by_item3_ratio(self.data)
            self.result_text.insert(tk.END, "✅ 数据已按第三项价值重量比非递增排序\n")
            self.result_text.insert(tk.END, sorted_data[['item_set_id', 'item3_ratio']].head().to_string() + "\n")
            self.result_text.see(tk.END)
        except Exception as e:
            messagebox.showerror("错误", f"排序失败：{str(e)}")
    
    def _solve(self):
        if self.data is None:
            messagebox.showwarning("警告", "请先读取数据！")
            return
        try:
            capacity = int(self.capacity_var.get())
            if capacity <= 0:
                raise ValueError("容量必须为正整数")
            solver = D01KP_Solver(self.data)
            self.solve_result = solver.solve(capacity)
            self.result_text.insert(tk.END, "\n========== 最优解结果 ==========\n")
            self.result_text.insert(tk.END, f"背包容量：{self.solve_result['capacity']}\n")
            self.result_text.insert(tk.END, f"最大价值：{self.solve_result['max_value']}\n")
            self.result_text.insert(tk.END, f"求解耗时：{self.solve_result['time_cost']:.6f}秒\n")
            self.result_text.insert(tk.END, "选中项集及物品：\n")
            for item in self.solve_result['selected_items']:
                self.result_text.insert(tk.END, f"项集{item['item_set_id']} - 物品{item['item_idx']}（重量：{item['weight']}，价值：{item['value']}）\n")
            self.result_text.insert(tk.END, "===============================\n")
            self.result_text.see(tk.END)
        except Exception as e:
            messagebox.showerror("错误", f"求解失败：{str(e)}")
    
    def _export_result(self):
        if self.solve_result is None:
            messagebox.showwarning("警告", "请先求解最优解！")
            return
        try:
            file_path = export_result(self.solve_result, self.export_type_var.get())
            self.result_text.insert(tk.END, f"✅ 结果已导出到：{file_path}\n")
            self.result_text.see(tk.END)
            messagebox.showinfo("成功", f"结果已导出到：{file_path}")
        except Exception as e:
            messagebox.showerror("错误", f"导出失败：{str(e)}")