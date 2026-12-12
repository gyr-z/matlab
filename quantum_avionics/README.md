# Quantum Avionics Corridor Admission — Simulation Code, Data & Figure Pipeline

本目录汇总了无人机走廊准入与跨域量子票据研究的**全部仿真源码、单元测试、冻结实验数据、中文分析报告以及 *Nature* 风格纯矢量 TikZ 绘图管线**（仅包含代码与公开数据，不含未投稿论文 `.tex`/`.pdf` 正文），与仓库根目录的 `run_geofence_1d.m` 并列存放。

## 一、核心代码与结果快速定位

| 研究模块 | 核心仿真 / 检查源码 | 冻结结果与数据入口 |
| --- | --- | --- |
| **1. 走廊准入与 Pareto 前沿** | `reproduce/uav_tase_manuscript_20261028/analysis/gate_comparison.py`<br>`reproduce/uav_tase_manuscript_20261028/analysis/gate_pareto.py`<br>`reproduce/uav_tase_manuscript_20261028/analysis/gate_pareto_figures.py`<br>`reproduce/evaluate_coupling.py` | 配对轨迹、速度扫描与压力表：`reproduce/frozen/`（`gate_trials.csv`、`fixed_frontier.csv`、`admissions_by_speed.csv`、`speed_zoom.csv`、`signed_replay.csv` 等）<br>中文报告与静态图：`evidence/gate_pareto_report_zh.md`、`evidence/fig1–fig3*.png` |
| **2. 跨域 BB84 量子票据服务** | `reproduce/uav_tase_manuscript_20261028/analysis/handover_simulation.py`<br>`reproduce/uav_tase_manuscript_20261028/analysis/handover_protocol.py`<br>`reproduce/uav_joint_assurance_20261028/experiments.py`<br>`reproduce/uav_joint_assurance_20261028/quantum.py` | 双启动对比：`reproduce/frozen/handover_simulation.json`<br>250 ms 呈现窗口曲线：`reproduce/frozen/honest_window_scan.csv`<br>全配置扫描：`supplementary/data/quantum_all_configurations.csv` |
| **3. 机载撤权原型与有界状态检查** | `reproduce/uav_joint_assurance_20261028/protocol.py`<br>`reproduce/uav_joint_assurance_20261028/state_model.py`<br>`reproduce/uav_tase_manuscript_20261028/analysis/session_corridor_bridge.py`<br>`reproduce/uav_tase_manuscript_20261028/analysis/gate_comparison.py` | 36 次主机延迟与重启重放探针：`reproduce/frozen/software_probes.csv`<br>有界状态检查结果：`supplementary/data/model_results.json`<br>签名来源与联调记录：`reproduce/frozen/execution_link_evidence.json` |
| **4. 调度隔离、故障与能量压力** | `reproduce/uav_joint_assurance_20261028/mission.py`<br>`reproduce/uav_joint_assurance_20261028/harness.py`<br>`reproduce/uav_joint_assurance_20261028/run.py` | 调度超期结果：`reproduce/frozen/scheduling_results.json`<br>任务、网关断联与剩余能量：`supplementary/data/mission_results.json`<br>导航角点包络：`supplementary/data/navigation_corners.csv` |
| **5. *Nature* 风格纯矢量 TikZ 绘图** | `scripts/build_nature_figures.py`（零第三方依赖） | 绘图坐标：`data/extracted_plot_data.json`<br>6 张独立矢量图与预览入口：`figures/fig1–fig5`、`figS1`、`preview_all.tex` |

## 二、目录结构

```text
quantum_avionics/
├── Makefile                                   # 复现与校验入口：make replay figures check / nature-figures / test
├── README.md
├── .gitignore
├── data/
│   ├── new_results.json                       # 12 月 11 日耦合复演与压力评估主结果
│   └── extracted_plot_data.json               # Nature 风格 TikZ 绘图精确坐标数据
├── reproduce/
│   ├── requirements.txt                       # Python 3.12 完整仿真依赖
│   ├── evaluate_coupling.py                   # 服务-飞行耦合复演、无线延迟重加权与运动学/导航压力评估
│   ├── make_assets.py                         # Matplotlib 矢量图与表格行生成脚本
│   ├── check_draft.py                         # 冻结数据 SHA-256 与全量指标一致性校验脚本
│   ├── frozen/                                # 19 份冻结 CSV/JSON 原始试验与仿真归档
│   ├── uav_joint_assurance_20261028/          # 量子票据、协议、状态模型、任务/调度与单元测试
│   └── uav_tase_manuscript_20261028/analysis/ # 走廊门对照、Pareto 前沿、交接模拟与单元测试
├── supplementary/
│   └── data/                                  # 补充材料 JSON/CSV 归档（模型检查、任务、量子参数与溯源清单）
├── evidence/
│   ├── gate_pareto_report_zh.md               # 走廊门 Pareto 对照中文分析报告与独立复现命令
│   ├── paired_admissions.csv                  # 配对准入统计表
│   └── fig1–fig3*.png                         # Pareto 前沿、闭合速度交叉与决策相位图
├── scripts/
│   └── build_nature_figures.py                # 纯 Python 标准库 Nature 风格 TikZ 矢量图生成器
└── figures/
    ├── fig1_architecture.tex                  # Fig. 1 系统架构示意图
    ├── fig2_provider_service.tex              # Fig. 2 双启动率与诚实呈现窗口
    ├── fig3_pareto.tex                        # Fig. 3 固定等待 Pareto 前沿
    ├── fig4_phase_and_speed.tex               # Fig. 4 闭合速度交叉与 6 / 9 m/s 轨迹
    ├── fig5_faults.tex                        # Fig. 5 调度超期、主机延迟分布与故障重放
    ├── figS1_timing_window.tex                # Fig. S1 时钟窗口分离示意图
    └── preview_all.tex                        # 可独立编译的 6 图合集预览入口
```

## 三、快速复现命令

### 1. 校验全部冻结结果与 SHA-256（仅需 Python 3 标准库）

```bash
cd quantum_avionics
make check
```

### 2. 复现 12 月 11 日耦合评估、图表与一致性检查

建议使用 Python 3.12 安装 `reproduce/requirements.txt` 中的依赖后运行：

```bash
cd quantum_avionics
python3 -m pip install -r reproduce/requirements.txt
make replay figures check
```

运行全部单元测试（含走廊门、Pareto 前沿与联合协议测试）：

```bash
cd quantum_avionics
make test
```

若需单独复跑 Pareto 分析（输入文件为 `reproduce/frozen/gate_trials.csv`）：

```bash
cd quantum_avionics
PYTHONPATH=reproduce python3 -B -m uav_tase_manuscript_20261028.analysis.gate_pareto \
  --input reproduce/frozen/gate_trials.csv --output rerun
```

### 3. 重新生成 / 预览 *Nature* 风格纯矢量 TikZ 图表

仅需 Python 3 标准库（不依赖 `matplotlib` / `numpy`）：

```bash
cd quantum_avionics
make nature-figures

# 本地编译全部 6 张矢量图预览 PDF（需 pdflatex）
cd figures && pdflatex preview_all.tex
```

如需将 6 张 *Nature* 风格矢量图一键替换到本地未公开的 IEEEtran 论文源码：

```bash
python3 quantum_avionics/scripts/build_nature_figures.py \
  --manuscript /path/to/local_manuscript.tex \
  --output /path/to/local_manuscript_nature.tex
```
