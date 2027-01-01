# equity-research-sop-skill

一套面向 **A 股与港股深度研报** 的机构级标准化写作工作流（7 步 SOP Agent Skill），提炼自 **7 家境内头部券商**（中金、中信、华泰、广发、申万宏源、国泰海通、天风）与 **4 家全球投行**（摩根士丹利、摩根大通、高盛、瑞银）的公开研究框架，并内置 22 条投研审校防错规则与自动化检查脚本。

## 目录结构

```text
equity-research-sop-skill/
├── SKILL.md                          # 核心入口：触发描述 + 7 步 SOP + 硬性防错门禁
├── README.md                         # 使用说明与安装指南
├── LICENSE                           # MIT License
├── references/
│   ├── broker-frameworks.md          # 11 家境内外机构研报逻辑框架与评级体系对照
│   ├── formulas-and-definitions.md   # 核心定量公式、防重复口径与两套评级定义
│   └── peer-review-guardrails.md     # 22 条投研严谨性避坑清单
├── templates/
│   ├── single-stock-report.md        # 个股深度 / 通用研报填空模板
│   └── market-strategy-report.md     # A/H 股策略展望专用轻量骨架
├── examples/
│   └── ningbo-dongli-002164.md       # 示范稿：宁波东力（002164.SZ）深度研报（2026-12-30）
└── scripts/
    └── check_report.py               # 零依赖 Python 3 自动校验脚本
```

## 快速安装

### 方式一：配合支持 `SKILL.md` 的 Agent 工具使用

```bash
git clone https://github.com/<your-username>/equity-research-sop-skill.git
```

将整个仓库目录复制到对应工具的 skills 目录（例如 Claude Code 的 `~/.claude/skills/equity-research-sop-skill` 或项目内 `.claude/skills/`），或直接在支持导入 Skill 包的平台上传。

### 方式二：直接作为研报写作规范与模板使用

- 写个股深度：复制 `templates/single-stock-report.md` 替换方括号 `[...]` 占位符。
- 写市场策略：复制 `templates/market-strategy-report.md`。
- 成稿后运行自动校验：

```bash
python3 scripts/check_report.py examples/ningbo-dongli-002164.md
```

## 核心特色

1. **评级体系严格拆分**：区分股票评级（Buy/Neutral/Sell 或 买入/增持/中性/卖出）与行业/市场配置评级（OW/MW/UW）。
2. **三情景目标价数学严谨**：强制 `EPS` 与 `P/E` 时间窗口匹配（NTM 对 NTM / FY 对 FY），目标价严格按 `Σ P_i × V_i` 概率加权。
3. **A/H 资金供需去重**：A 股与港股分表、统一币种、区分需求与供给，修正分红再投资与回购注销口径。
4. **传闻与事实隔离**：严格区分已披露公告与市场传闻，避免把未证实利好写入基准情景盈利预测。
5. **自动化防错脚本**：`scripts/check_report.py` 可检测混用评级、缺失免责声明、三情景概率加总不为 100%、以及未清理的 `[...]` 模板占位符。

## 免责声明

本仓库仅提供投资研究分析的方法论、写作框架与示范模板，**不构成任何证券买卖或投资建议**。`examples/` 中示范数据截止至 **2026 年 12 月 30 日**，仅作格式与逻辑展示之用。
