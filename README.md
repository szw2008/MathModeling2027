# MathModeling2027 · 数学建模学习资料

2027 年数学建模备赛资料、Python 示例代码、数据、Notebook 与回归论文示例。
本仓库用于保存和分享可移植的学习资料；Windows 专用软件运行库不纳入版本控制。

## 资料内容

| 路径 | 内容 |
| --- | --- |
| `2027年全国大学生数学建模竞赛备赛手册.docx/.pdf` | 备赛时间线、分工、方法训练与工具建议 |
| `2027数学建模学习资料与购书清单.docx/.pdf` | 学习资料与购书清单 |
| `一元线性回归_答辩论文示例.docx/.pdf` | 回归建模论文、答辩流程与格式示例 |
| `code/hello_mathmodeling.py` | 环境自检：SciPy/PuLP 线性规划、线性回归、绘图 |
| `code/linear_regression_basic.py` | 弹簧伸长量与拉力的一元线性回归 |
| `code/linear_regression_paper.py` | statsmodels OLS 显著性检验、置信/预测区间、残差图 |
| `data/spring_force_elongation.csv` | 10 组弹簧伸长量—拉力教学模拟数据 |
| `notebooks/demo.ipynb` | 已执行的 Jupyter 环境自检与回归绘图 |
| `*.png`、`regression_summary.txt` | 实际运行代码生成的结果 |
| `requirements-mathmodeling.txt` | F 盘原始版本清单（留档） |
| `requirements-installed.txt` | 经本机真实运算验证的实装直接库清单 |
| `使用说明.txt`、`环境验证报告.txt` | 本机环境、软件路径及验证结果说明 |

## 快速开始

1. 先阅读备赛手册与学习资料清单。
2. Python 3.13.9 环境下阅读 `requirements-installed.txt`，然后运行：

   ```powershell
   python code\hello_mathmodeling.py
   python code\linear_regression_basic.py
   python code\linear_regression_paper.py
   ```

3. 或用 JupyterLab / VS Code 打开 `notebooks/demo.ipynb`，选择
   `Python 3.13.9 (数学建模)` 内核。

## 环境与兼容性

- 资料要求 Python 3.12+；本机实测为 Python 3.13.9 x64。
- 原清单中的 pandas 3.1.2、scikit-learn 1.10.0、statsmodels 0.15.0 在这台启用了
  Windows 智能应用控制的电脑上存在二进制阻止或接口不兼容，因此实际可运行组合为
  **pandas 2.3.3、scikit-learn 1.9.1、statsmodels 0.14.5**；其余清单版本保持一致。
- 额外验证了 cvxpy 1.9.4、PyQt5 5.15.11。
- 教学数据为模拟数据，不是真实实验数据；正式国赛论文需匿名。

## 仓库

公开仓库：<https://github.com/szw2008/MathModeling2027>

仓库仅包含资料和源码。`Python313/`、`VSCode/`、`Git/`、`GitHubCLI/`、
`GitHubDesktop/` 等按平台安装的软件目录以及缓存已由 `.gitignore` 排除。
