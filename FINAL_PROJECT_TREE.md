# 当前项目目录

```text
tbm-plc-process-analysis/
  README.md / AGENTS.md / CURRENT_ROUTE.json
  PROJECT_TECHNICAL_GUIDE_FOR_PAPER.md
  ROUTE_CONSOLIDATION_REPORT.md / ARCHIVE_RESTORE_GUIDE.md
  docs/                       同一当前方法说明
  tbm_process/                正式链路和在用共享组件
  scripts/run_integrated_report.py   唯一日报入口
  scripts/                    上游处理、查询和检查工具
  configs/                    不变的现有配置
  tests/                      原回归及入口/归档边界测试
  experiments/
    plc_mapping_repair_v1/    在用PLC缓存和修复来源
    plc_standardized_export_20261025/
    paper_chapter4_evidence_audit_v1/
  local_data/                 本机检索及回归依赖
  datasets/                   仅测试数据，不是portable生成方式
  outputs/                    后续新输出
  .cache/                     本机在用模型缓存
  .env / .git                 原位保留，不归档密钥
```

研究实验、旧报告、旧脚本、旧总结和盘点移到同级外部归档，不在正式目录内保留另一套路线。具体清单与SHA见ROUTE_CONSOLIDATION_REPORT及外部archive_manifest.csv。
