# 核心定量公式、去重口径与评级定义

## 1. 宏观与财政脉冲（防重复口径）

$$\text{AFD}_t (\% \text{ GDP}) = \frac{\text{一般公共预算官方赤字} + \text{预算稳定调节基金及结转结余净调入} + \text{地方专项债净融资*} + \text{未计入官方赤字的特别国债与准财政工具增量*}}{\text{名义 GDP}_t}$$

$$\text{财政脉冲} = \Delta \text{AFD}_t = \text{AFD}_t - \text{AFD}_{t-1} \quad (\text{单位：pct of GDP})$$

- 剔除专项债与政府性基金结转结余调入之间的交叉重算部分；特别国债若已入官方赤字，严禁重复计入。
- 严格区分 **AFD 水平值** 与 **ΔAFD 财政脉冲**。

## 2. 盈利归因（加权平均股本）

$$1 + g_{\text{EPS}} = (1 + g_{\text{Revenue}}) \times \left(\frac{\text{NPM}_t}{\text{NPM}_{t-1}}\right) \times \left(\frac{\text{AvgShares}_{t-1}}{\text{AvgShares}_t}\right)$$

- 股本必须采用加权平均稀释股本 `AvgShares`，单位统一为百分点（`pct`，1 pct = 100 bps）。
- 海外业务利润贡献占比优先采用分部报告口径：`海外分部营业利润 ÷ 公司总营业利润`。

## 3. 估值锚定、ERP 与 A/H 溢价

- **股权风险溢价 ERP**：`1 / Index NTM P/E - R_f`。港股/离岸中资股须注明盈利币种（多为 CNY）与无风险利率币种（HKD/USD vs CNY）的匹配处理或汇率差假设。
- **估值偏离度**：严格二选一——`均值 ± 标准差（Mean ± SD）` 或 `中位数 ± MAD / 历史分位`。
- **A/H 溢价率**：`(P_A / (P_H × FX_{1 HKD = X CNY}) - 1) × 100%`。若报价为 `1 CNY = Y HKD`，分母改为 `P_H / Y`。

## 4. 三情景概率加权目标价

$$\text{Weighted Target Price} = \sum P_i \cdot V_i = P_{\text{Bear}} V_{\text{Bear}} + P_{\text{Base}} V_{\text{Base}} + P_{\text{Bull}} V_{\text{Bull}}$$

- `EPS` 与 `P/E` 时间窗口必须严格一致（`NTM × NTM` 或 `FY × FY`）。
- 隐含加权 P/E = `Weighted Target Price ÷ Weighted EPS`，严禁使用 `加权 EPS × 加权 P/E` 反推目标价。

## 5. 两套独立评级定义

### A. 股票评级（Stock Rating——针对单只股票）
- **相对收益口径（6–12 个月）**：`买入`（跑赢基准 ≥15%/20%）、`增持`（+5%~+15%）、`中性`（-5%~+5%）、`卖出`（跑输基准 ≥5%）。
- **绝对回报口径（参考瑞银 12 个月公式）**：`FSR = 预期股价涨幅 + 总股息率`；`MRA = 1 年期当地无风险利率 + 5.0%`。`Buy`：`FSR > MRA + 6%`；`Neutral`：`MRA - 6% ≤ FSR ≤ MRA + 6%`；`Sell`：`FSR < MRA - 6%`。

### B. 行业 / 市场配置评级（Industry / Strategy View）
- `超配 (OW)`：预计表现强于基准指数。
- `标配 (MW)`：预计表现与基准指数基本持平。
- `低配 (UW)`：预计表现弱于基准指数。
