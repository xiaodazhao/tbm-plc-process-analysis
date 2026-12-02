# 数据链与路径

## 当前运行依赖

- 已有分析：`experiments/plc_mapping_repair_v1/replay/after`。
- 与分析口径绑定的事实：`experiments/plc_mapping_repair_v1/impact/report_facts/after`。
- 本地原始/标准化资料：桌面`伯舒拉岭数据`，不在本次整理范围，不改动。
- 地质数据库：桌面`TBM_时空地质证据库_v1_20261027/20261027T144445/geology.sqlite`。
- 旧地质注册资料：桌面`TBM9_地质证据与PLC对照_v1_20261025/地质证据包.json`，当前CLI仍依赖。
- `local_data/engineering_context`：设计PDF、来源及检索结果；`local_data/publication_regression`、`datasets/portable_30`用于已有回归和兼容读取。

路径由现有CLI配置控制，本轮不搬迁这些运行依赖，不重跑329天PLC。

## 口径

329天、1,236,761条为历史修复快照总量；30天正式实验为107,352条。平台、稳定阶段、合格稳定样本分别统计，不能当成同一个“循环数”。有效支持时间使用保存的逐样本dt；数据缺口不是停机。盾首整米读数的首末差不能当作高精度测量进尺。

TSP/HSP预测、施工期素描观察、设计背景分开组织。素描历史名称视为同一套来源，SQLite旧记录与生成时刷新JSON不相加。可用日期和观察日期不是同一个概念。

## 历史实验

freeze2的完整缓存、原请求响应和报告已经外移，不能继续使用不存在的旧路径。第四章审计支持按archive_manifest解析历史文件；冻结实验程序自身保留原路径不改，运行前按ARCHIVE_RESTORE_GUIDE恢复相应完整目录。恢复不覆盖当前文件，也不修改原实验。
