# -*- coding: utf-8 -*-
"""
论文用补充脚本：
- 用 statsmodels 做 OLS 估计和显著性检验
- 输出系数、标准误、t、p、R²、RMSE、预测区间
- 生成残差图 linear_regression_residuals.png
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.metrics import mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "spring_force_elongation.csv"
RESID_PATH = ROOT / "linear_regression_residuals.png"

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False


def main():
    df = pd.read_csv(DATA_PATH)
    x = df["elongation_mm"]
    y = df["force_N"]

    # 带截距的 OLS：F = b + a * x
    X = sm.add_constant(x)
    model = sm.OLS(y, X).fit()

    # 控制台输出完整回归结果
    print(model.summary())

    y_hat = model.fittedvalues
    resid = model.resid
    rmse = np.sqrt(mean_squared_error(y, y_hat))
    r2 = r2_score(y, y_hat)

    print("\n=== 关键结果 ===")
    print("参数：", model.params.to_dict())
    print("标准误：", model.bse.to_dict())
    print("t 值：", model.tvalues.to_dict())
    print("p 值：", model.pvalues.to_dict())
    print("95% 置信区间：\n", model.conf_int())
    print(f"R² = {r2:.6f}")
    print(f"调整 R² = {model.rsquared_adj:.6f}")
    print(f"F = {model.fvalue:.2f}, p = {model.f_pvalue:.3e}")
    print(f"SSE = {model.ssr:.6f}, RMSE = {rmse:.4f} N")
    print(f"残差均值 = {resid.mean():.6f}, 最大绝对残差 = {resid.abs().max():.4f} N")

    # 预测 x = 6.5 mm
    new_data = pd.DataFrame({"const": [1.0], "elongation_mm": [6.5]})
    pred = model.get_prediction(new_data).summary_frame(alpha=0.05)
    print("\n预测 x = 6.5 mm：")
    print(pred.to_string(index=False))

    # 保存统计摘要
    summary_path = ROOT / "regression_summary.txt"
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write(model.summary().as_text())
        f.write("\n\n=== 预测 x=6.5 mm ===\n")
        f.write(pred.to_string(index=False))
    print("\n统计摘要已保存：", summary_path)

    # 残差图
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(x, resid, color="#1f77b4", label="残差")
    ax.axhline(0, color="red", linestyle="--", linewidth=1, label="零线")
    ax.axhline(rmse, color="gray", linestyle=":", linewidth=1, label="±RMSE")
    ax.axhline(-rmse, color="gray", linestyle=":", linewidth=1)
    ax.set_title("一元线性回归残差图", fontsize=14)
    ax.set_xlabel("伸长量 x (mm)")
    ax.set_ylabel("残差 (N)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(RESID_PATH, dpi=150)
    print("残差图已保存：", RESID_PATH)


if __name__ == "__main__":
    main()
