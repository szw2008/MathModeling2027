# -*- coding: utf-8 -*-
"""
最基础的一元线性回归示例：
用弹簧伸长量 x 预测拉力 F。

数据文件：data/spring_force_elongation.csv
运行方式：在项目根目录执行
    python code/linear_regression_basic.py

说明：
- 只使用已经安装的库：pandas、numpy、matplotlib、scikit-learn
- 脚本只保存图片，不弹窗；如需弹窗，删除 matplotlib.use("Agg")，
  并在末尾加上 plt.show()
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 项目根目录：code 文件夹的上一级
ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "spring_force_elongation.csv"
OUT_PATH = ROOT / "linear_regression_result.png"

# 让 Matplotlib 正常显示中文
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False


def main():
    # 1. 读取数据
    df = pd.read_csv(DATA_PATH)
    print("数据文件：", DATA_PATH)
    print("数据前 5 行：")
    print(df.head().to_string(index=False))

    # 2. 准备自变量 x 和因变量 y
    #    注意：x 需要是二维数组，形状为 (样本数, 1)
    x = df[["elongation_mm"]].values
    y = df["force_N"].values

    # 3. 建立并训练一元线性回归模型：F = a * x + b
    model = LinearRegression()
    model.fit(x, y)

    # 4. 输出模型参数
    a = model.coef_[0]
    b = model.intercept_
    y_pred = model.predict(x)
    r2 = r2_score(y, y_pred)
    rmse = np.sqrt(mean_squared_error(y, y_pred))

    print("\n=== 一元线性回归结果 ===")
    print(f"回归方程：F = {a:.4f} * x + {b:.4f}")
    print(f"斜率 a = {a:.4f} N/mm")
    print(f"截距 b = {b:.4f} N")
    print(f"R² = {r2:.6f}")
    print(f"RMSE = {rmse:.4f} N")

    # 5. 预测：伸长 6.5 mm 时的拉力
    x_new = 6.5
    y_new = model.predict([[x_new]])[0]
    print(f"\n预测：x = {x_new:.1f} mm 时，F ≈ {y_new:.2f} N")

    # 6. 画图
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(x.ravel(), y, color="#1f77b4", label="实验数据")
    x_line = np.linspace(x.min(), x.max(), 100).reshape(-1, 1)
    ax.plot(x_line, model.predict(x_line), color="red", label="回归直线")
    ax.scatter(
        [x_new],
        [y_new],
        color="orange",
        marker="*",
        s=160,
        label=f"预测点 x={x_new} mm",
    )
    ax.set_title("一元线性回归：弹簧伸长量与拉力", fontsize=14)
    ax.set_xlabel("伸长量 x (mm)")
    ax.set_ylabel("拉力 F (N)")
    ax.legend()
    ax.grid(alpha=0.3)
    ax.text(
        0.02,
        0.95,
        f"F = {a:.3f}x + {b:.3f}\nR² = {r2:.4f}",
        transform=ax.transAxes,
        va="top",
        fontsize=11,
        bbox=dict(boxstyle="round", facecolor="white", alpha=0.8),
    )
    fig.tight_layout()
    fig.savefig(OUT_PATH, dpi=150)
    print(f"\n图像已保存：{OUT_PATH}")


if __name__ == "__main__":
    main()
