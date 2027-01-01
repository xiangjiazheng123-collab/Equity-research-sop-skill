---
name: a-hk-equity-research-sop
description: Institutional A-share and Hong Kong stock equity research report workflow (7-step SOP) distilled from 7 domestic Chinese brokerages (CICC, CITIC, Huatai, GF, SWHY, Guotai Haitong, Tianfeng) and 4 global banks (Morgan Stanley, J.P. Morgan, Goldman Sachs, UBS). Use when writing single-stock deep dives, sector reports, or A/H market strategy outlooks, or when auditing equity research drafts for methodology rigor. Do NOT trigger for quick stock quotes, brief news summaries, or casual translation.
---

# A 股 / 港股深度研报 7 步 SOP

在撰写 A 股或港股的**个股深度、行业深度或策略展望研报**时，严格执行本工作流。详细方法论与公式按需读取 `references/`，输出骨架按需读取 `templates/`。

## 标准 7 步执行流程

1. **锚定分歧（Where We Are Different）**
   - 用一句话给出可证伪的核心判断，禁止“震荡上行、关注结构性机会”等模糊套话。
   - 列明市场共识、非共识证据与验证窗口（60 天战术 / 6–12 个月配置 / 跨年周期）。
2. **宏观与政策定量底座**
   - 将定性政策语言翻译为广义财政赤字率水平（`AFD`）与财政脉冲（`ΔAFD`），严格执行去重规则（详见 `references/formulas-and-definitions.md`）。
   - 明确利率、PPI、名义 GDP 与汇率（CNH/HKD/USD）假设及换汇基准日期。
3. **分子端盈利归因与事实核验**
   - 使用加权平均稀释股本进行 `Sales × NPM ÷ AvgShares` 三因子拆解，单位统一为百分点（`pct`）。
   - 涉及海外业务占比，优先采用分部报告口径（`海外分部营业利润 ÷ 总营业利润`）。
   - **传闻防误判硬门禁**：严格区分“官方公告/经核实财报”与“市场传闻/自媒体摘要”；未经证实的订单或合作传闻严禁写入 `Base` 情景盈利预测，只能列为 `Bull` 情景或上行观察指标。
4. **分母端估值锚定与三情景目标价**
   - 保持 EPS 与 P/E **时间口径严格匹配**（`NTM EPS × NTM P/E` 或 `FY27E EPS × FY27E P/E`）。
   - 历史偏离度二选一：要么 `均值 ± 标准差（Mean ± SD）`，要么 `中位数 ± MAD / 历史分位`；严禁写“中位数 ± SD”。
   - 概率加权目标价严格按 `Σ (P_i * V_i)` 计算；隐含加权 P/E 定义为 `加权目标价 ÷ 加权 EPS`，严禁反向相乘。
5. **资金供需与情绪校验**
   - A 股（亿元人民币）与港股（亿港元）分表列示、统一币种、区分“股票需求”与“股票供给”，剔除港股通重复计算。
   - 现金分红仅按假设再投资率计入需求；回购注销列为供给抵减项；两融余额占流通市值比作为 A 股独立情绪指标单列。
   - 核实沪深港通北向资金披露口径变化，删除已不可得的高频实时序列并注明替代指标。
6. **配置与催化剂日历**
   - 拆分正交维度：“风格/周期属性”（成长/价值/红利/周期）与“主题/敞口”（出海/AI/反内卷），禁止混列；“资本开支”属于驱动变量，不得作为估值锚。
   - 附上未来 3–6 个月关键事件与业绩验证日历。
7. **风险提示、推翻阈值与合规自检**
   - 写明双向风险与具体的**观点推翻阈值（Thesis Flip Triggers）**。
   - 成稿后对照 `references/peer-review-guardrails.md` 自检，并可运行 `python3 scripts/check_report.py <报告路径.md>` 做自动化规则校验。

## 硬性禁止事项（Guardrails）

- **禁止混用评级层级**：股票评级（`买入/增持/中性/卖出` 或 `Buy/Neutral/Sell`）与行业/市场配置评级（`超配 OW / 标配 MW / 低配 UW`）必须分开列示，严禁出现“买入/超配(OW)”合并写法。
- **禁止臆测缺失数据**：未披露的扣非净利、分部毛利或机构一致预期须如实留空或标注来源范围。
- **必须附带免责声明**：文末须包含不构成投资建议的合规免责声明与数据截止日期。
