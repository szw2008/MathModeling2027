# -*- coding: utf-8 -*-
"""
数学建模环境自检脚本。
运行后会在当前目录生成 demo.png。
"""

import tkinter
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from scipy.optimize import linprog
from sklearn.linear_model import LinearRegression
import pulp

# 中文字体：Windows 自带的微软雅黑
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False


def main():
    print("Python 环境自检")
    print("tkinter TkVersion:", tkinter.TkVersion)
    print("numpy:", np.__version__)
    print("pandas:", pd.__version__)
    print("matplotlib:", matplotlib.__version__)
    print("matplotlib backend:", matplotlib.get_backend())

    # 1. 线性规划：max 3x + 5y
    #    s.t. x <= 4, y <= 6, 3x + 2y <= 18, x,y >= 0
    res = linprog(
        c=[-3, -5],
        A_ub=[[3, 2]],
        b_ub=[18],
        bounds=[(0, 4), (0, 6)],
        method="highs",
    )
    print(f"SciPy 线性规划最优值 = {-res.fun:.2f}, x = {res.x[0]:.2f}, y = {res.x[1]:.2f}")

    # 2. 用 PuLP 再算一遍
    prob = pulp.LpProblem("demo_linear_program", pulp.LpMaximize)
    x = pulp.LpVariable("x", lowBound=0, upBound=4)
    y = pulp.LpVariable("y", lowBound=0, upBound=6)
    prob += 3 * x + 5 * y
    prob += 3 * x + 2 * y <= 18
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    print(f"PuLP 线性规划最优值 = {pulp.value(prob.objective):.2f}, x = {x.varValue:.2f}, y = {y.varValue:.2f}")

    # 3. 一元线性回归
    rng = np.random.default_rng(2027)
    X = np.linspace(1, 20, 20).reshape(-1, 1)
    y_data = 2.5 * X.ravel() + 1.2 + rng.normal(0, 1.5, size=20)
    model = LinearRegression().fit(X, y_data)
    print(f"拟合直线: y = {model.coef_[0]:.3f}x + {model.intercept_:.3f}")

    df = pd.DataFrame({"x": X.ravel(), "y": y_data})
    print("pandas 数据前 3 行:")
    print(df.head(3).to_string(index=False))

    # 4. 画图并保存
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(X.ravel(), y_data, label="原始数据")
    ax.plot(X.ravel(), model.predict(X), color="red", label="拟合直线")
    ax.set_title("数学建模环境自检：一元线性回归")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("demo.png", dpi=150)
    print("已保存图表: demo.png")
    # 如果要在窗口中显示图表，取消下面一行的注释：
    # plt.show()


if __name__ == "__main__":
    main()