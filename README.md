# Olist 电商业务指标体系分析

基于巴西电商平台 Olist 真实数据（约 9.9 万订单、8 张表）的 SQL 业务分析，搭建完整指标体系并做 RFM 用户分层。

## 数据说明

- 数据集：Brazilian E-Commerce Public Dataset by Olist
- 下载链接：[Kaggle — Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- 规模：约 9.9 万订单、9.5 万客户、8 张表（orders / order_items / products / customers / sellers / payments / reviews / geolocation）

> 注：原始 CSV 未上传至仓库。复现时请从上方链接下载 Olist 数据集，放入本目录后运行 `建库.py` 生成 `olist.db`（脚本会跳过 61MB 的 geolocation 表）。

## 分析内容

### 搭建的指标体系

| 指标 | 结果 |
|---|---|
| 总 GMV | 约 1349 万雷亚尔 |
| 订单量 | 98,199 单（日均约 134 单） |
| 客单价 | 约 120 雷亚尔（低价高频路线） |
| 月度 GMV 趋势 | 4.4 万 → 88 万，两年翻约 20 倍 |
| 各州排名 | SP 圣保罗占 38%，一家独大 |
| 品类 Top10 | 健康美容居首 |
| 支付方式 | 信用卡占绝对主导 |
| 复购率 | 3.12% |

### RFM 用户分层

- 高价值客户仅占 **1.41%**，近半客户已流失
- 23.9% 的"重要发展客户"（近期活跃、高消费、只买 1 次）是最大复购机会点

### 窗口函数应用

- 客户累计消费占比（二八法则验证）：前 20% 头部客户贡献约 56.9% GMV，属于"偏集中、但不到二八"的生意结构。

## 技术栈

- **SQL / SQLite**：多表 JOIN、CTE、CASE WHEN、窗口函数（ROW_NUMBER、SUM OVER）、聚合
- **Python**：pandas（`read_sql_query` 执行 SQL）

## 文件结构

```
├── olist SQL.ipynb   # SQL 分析（8 指标 + RFM + 窗口函数，每个指标附结论）
└── 建库.py            # 读 8 个 CSV 建 SQLite 数据库
```
