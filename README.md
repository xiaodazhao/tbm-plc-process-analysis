# TBM施工日报自动生成

## 唯一正式路线

本项目只维护一条日报生成路线，不再提供旧版、便携版、六章版或候选版切换。当前方法以[技术说明书](PROJECT_TECHNICAL_GUIDE_FOR_PAPER.md)和[路线登记](CURRENT_ROUTE.json)为准。历史实验是研究证据，不是其他正式系统。

```text
已有PLC质量处理与平台/阶段缓存 + 地质预报/施工期素描/设计资料
→ 当日统计、地质时间准入与实际推进范围/前方20 m匹配
→ 结构化信息与来源组织（包含气体及适用的设计参考）
→ 内容规划 → 正文生成 → 全文编辑 → 内容检查及既有一次定向修订
→ 通过当前规则后输出HTML/PDF与来源索引
```

唯一日报命令入口：`scripts/run_integrated_report.py`。
实际调用：`engineering_reporting.cli.main → pipeline.run`。
没有`--profile portable`；旧生成脚本已移至项目外，不再作为项目运行方式。

## 运行

本机Python：`/Users/zhaoxiaoda/miniconda3/envs/LLMenv/bin/python`。
依赖见三个`requirements*.txt`。原始数据、地质SQLite、注册资料仍为本机外部依赖，不随代码克隆自动获得。

```bash
conda activate LLMenv
cd /Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis
python -B scripts/run_integrated_report.py --help
python -B scripts/run_integrated_report.py --date 2024-02-28 --dry-run --output-dir outputs/new_preparation
python -B -m pytest tests -q -p no:cacheprovider
```

`--dry-run`只准备证据和未发送请求，不生成模型正文，也不等于完整日报成功。真正生成需要明确执行非dry-run命令并具备本机API配置；始终使用新的输出目录，不覆盖原研究资料。此次收拢未调用API。

## 正式目录

|位置|职责|
|---|---|
|`tbm_process/`|在用处理、统计、关联、规划生成、检查和渲染组件；旧名称的共享包不代表独立路线|
|`scripts/`|唯一日报入口及数据准备、查询和验证工具|
|`configs/`、根目录配置|现有参数、字段映射、工程上下文；本轮未调整|
|`tests/`|当前回归与无独立生成入口的历史辅助函数测试夹具|
|`experiments/plc_mapping_repair_v1/`|实际运行依赖的329天缓存及修复来源，保留原路径|
|`experiments/plc_standardized_export_20261025/`|现有标准化导出工具|
|`experiments/paper_chapter4_evidence_audit_v1/`|保留原路径的论文证据审计、图表及核查清单，不是生成路线|
|`local_data/`、`datasets/`、`.cache/`|检索资源、回归数据及在用本地模型缓存|
|`docs/`|与同一实际执行链一致的说明|
|`outputs/`|后续新运行输出位置；旧报告已移出|

## 版本与边界

2026-11-09维护：修复稳定统计缺项时的组装与显示中断，以及概况显示重新带回范围外地质位置的问题。缺项保留原说明，地质概况使用已裁剪适用文字；不补数，不改变PLC计算、地质准入、Prompt或核验规则。唯一日报入口不变；100天离线准备记录保存在项目外的`tbm-report/formal_experiment_100day_20261109/offline_completion/`，不覆盖历史实验。

当前采用原根目录已在用生产实现（基底提交`dfb349a1d09617bbe850e05474501278b31ce085`，保留既有显示范围修复），本轮只收拢入口、测试依赖及文档。未合并历史候选，未更改PLC算法、匹配规则、Prompt、核验器或旧实验成绩。没有新建Git提交或冻结标签；精确文件SHA和回归见[收拢记录](ROUTE_CONSOLIDATION_REPORT.md)。

实际推进范围与前方20 m范围分开；固定10 m单元不作为当前空间关联方法。预测、现场观察与设计参考分别保留资料性质。来源ID存在、规则PASS和PDF成功都不是工程事实准确率。当前修订行为及限制以实际生产代码和技术说明书为准，不能拿未合并候选的策略代替。

## 论文材料和历史文件

统一在项目外：[`tbm-plc-process-analysis-archive/consolidation_20261104/`](/Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis-archive/consolidation_20261104/README.md)。

- 本轮移出的研究资料：[统一查找入口](/Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis-archive/consolidation_20261104/START_RESEARCH_MATERIALS.md)。60天、E5、人工评价、工程复核和论文交接资料均保留原相对结构。
- 更早冻结实验：[`historical_experiments/experiments/`](/Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis-archive/ARCHIVE_README.md)。
- 原接受报告、旧入口、旧盘点和论文草稿均按本轮清单查找；没有删除研究资产。
- [恢复说明](ARCHIVE_RESTORE_GUIDE.md)、[实际目录](FINAL_PROJECT_TREE.md)。

后续AI工作须先读[AGENTS.md](AGENTS.md)，不得再把历史实验、候选或共享组件拼成第二条正式路线。
