# 正式日报执行说明

## 入口

只使用`scripts/run_integrated_report.py`，它无条件委托`engineering_reporting.cli.main`，后者进入`pipeline.run`。不再支持portable配置或旧独立生成脚本。

```bash
python -B scripts/run_integrated_report.py --date 2024-02-28 --dry-run --output-dir outputs/new_preparation
```

准备和真实模型生成是一条流水线的不同执行阶段，不是两套方法。dry-run保存工程信息及未发送请求，不完成正文或PDF。模型生成沿用当前接口，不由整理程序自动启动；必须用新目录保留失败与已有输出。

## 实际内容

- 第一章：当日施工总体情况。
- 第二章：2.1全天运行概况、2.2主要掘进区间、2.3气体监测。
- 第三章：3.1相关地质条件与当日机器响应、3.2现场记录与既有资料、3.3前方地质信息与设计参考。

统计及来源先进入同一结构化信息包，再规划和生成整篇报告，不是先写旧报告再追加气体。

模型接收精简字段与writing_view，不直接访问原始CSV/PDF，不等于获得完整data和sources。程序保留完整结构化依据。规划、生成、编辑和必要修订均按现有代码；本轮没有更改自动接受策略或将候选修复合并。

规则通过仍需工程语义复核；未通过时保留失败，不保证可降级生成待审PDF。气体是研究参考统计，设计条文为条件性参考，不可写成已经报警或已采取措施。

历史接受样例移至项目外`tbm-plc-process-analysis-archive/consolidation_20261104/project_assets/outputs/`，不是本轮重新生成或新增工程验收。
