# 运行环境说明（requirements）· 中文版

> 本文件是提交材料中 `requirements.txt`（补充材料 File S1 的运行环境）的**中文说明版**。`requirements.txt` 本身是给 pip 用的纯机器清单、无文字内容，故此处给出原清单 + 中文解释。

## 原始清单（requirements.txt）

```text
# Environment for the reproducibility scripts (Supplementary File S1)
# Python 3.13.9 (Windows). On this platform set KMP_DUPLICATE_LIB_OK=TRUE before importing torch.
numpy==2.3.5
scipy==1.16.3
matplotlib==3.10.6
torch==2.12.0
# mpart: platform-specific; not available here (transport_map used as a surrogate)
```

## 中文说明

- **Python 3.13.9**（Windows）：全部复现脚本的运行环境。
- **numpy 2.3.5**：数值计算基础库（数组、随机数、直方图统计）。
- **scipy 1.16.3**：统计与优化（检验、置换、分位数等）。
- **matplotlib 3.10.6**：绘图（论文图 1、图 2，600 dpi）。
- **torch 2.12.0**：神经网络估计器（NWJ 界）与传输映射代理估计器；本机为 **CPU 版**（`+cpu`）。
- ⚠️ 在本平台导入 `torch` **前**需设环境变量 `KMP_DUPLICATE_LIB_OK=TRUE`，以避开 libiomp5md 重复导致的 OMP Error #15。
- `mpart`：官方传输映射估计器所依赖的**平台特定**包，本环境**不可用**，因此论文中 `transport_map` **仅作代理**使用（不作定量证据）。

## 完整环境快照（对应 Supplementary 的 ENVIRONMENT）

| 项 | 值 |
|---|---|
| 操作系统 | Windows 11（build 26200） |
| Python | 3.13.9 |
| NumPy | 2.3.5 |
| SciPy | 1.16.3 |
| PyTorch | 2.12.0+cpu |
| mpart | 不可用（平台特定；transport_map 作为代理） |
| 并行进程 | 全量偏差–方差运行使用 6 个工作进程 |
| 运行时长 | 2100 格共 8837.7 秒（每格 4.208 秒） |
