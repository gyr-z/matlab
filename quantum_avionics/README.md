# Quantum Avionics Corridor Admission — Figure Pipeline & Plot Data

本目录整理了面向无人机走廊准入与跨域量子票据研究的 **Nature 期刊风格纯矢量 TikZ 绘图代码与原始绘图坐标数据**（仅包含代码与数据，不含未投稿论文正文或 PDF），与仓库根目录的 `run_geofence_1d.m` 并列存放。

## 目录结构

```text
quantum_avionics/
├── README.md
├── .gitignore
├── data/
│   └── extracted_plot_data.json     # 经核对的原始绘图数据（Fig. 2–5 曲线、Pareto 前沿、轨迹与 36 组探针）
├── scripts/
│   └── build_nature_figures.py      # 纯 Python 矢量 TikZ 绘图生成器（零第三方依赖）
└── figures/
    ├── fig1_architecture.tex        # Fig. 1 系统架构与双域时间尺标示意图
    ├── fig2_provider_service.tex    # Fig. 2 双启动率对比与诚实提交窗口曲线
    ├── fig3_pareto.tex              # Fig. 3 固定等待门 Pareto 前沿与状态门对比
    ├── fig4_phase_and_speed.tex     # Fig. 4 闭合速度准入交叉与 6 / 9 m/s 轨迹对照
    ├── fig5_faults.tex              # Fig. 5 调度超期、主机延迟分布与故障重放摘要
    ├── figS1_timing_window.tex      # Fig. S1 补充材料时钟窗口分离示意图
    └── preview_all.tex              # 可独立编译的 6 图合集预览入口
```

## 快速运行

### 1. 重新生成全部矢量图源码

仅需 Python 3 标准库（不依赖 `matplotlib` 或 `numpy`）：

```bash
cd quantum_avionics
python3 scripts/build_nature_figures.py
```

### 2. 本地预览全部图表（需 `pdflatex`）

```bash
cd quantum_avionics/figures
pdflatex preview_all.tex
```

### 3. 将图表一键替换到本地论文源码（可选）

若需将上述 *Nature* 风格矢量图替换到本地未公开的 IEEEtran 论文源码，可通过 `--manuscript` 与 `--output` 参数执行：

```bash
python3 quantum_avionics/scripts/build_nature_figures.py \
  --manuscript /path/to/local_manuscript.tex \
  --output /path/to/local_manuscript_nature.tex
```

## 制图风格说明

- **纯白画布与开放坐标轴**：去除阴影、卡片边框与密集背景网格，使用 `0.6 pt` 开放式 L 型坐标轴与短外向刻度。
- **NPG 色盲友好配色**：主色调统一为青绿 `#008B74`（状态门 / Timed QMT）、朱红 `#CF4A36`（不安全基线 / 违界）与靛蓝 `#3C5488`（固定前沿 / Provider 域）。
- **数据保真**：`data/extracted_plot_data.json` 中保留完整原始坐标、分位数与实测样本点，脚本仅重绘视觉样式，不修改任何定量数值。
