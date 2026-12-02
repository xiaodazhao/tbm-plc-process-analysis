# 正式路线收拢与目录整理记录

执行日期：2026-11-04。本次是入口与文件组织整理，不是新生成方法、候选合并或新一轮实验。

## 最终采用的唯一口径

`scripts/run_integrated_report.py → tbm_process.engineering_reporting.cli.main → pipeline.run`。

当前采用原根目录已经在用的生产源码及既有显示范围修复，基底HEAD为`dfb349a1d09617bbe850e05474501278b31ce085`；HEAD并非整个未提交工作树的字节版本。精确状态见新生成的FINAL_RELEASE_MANIFEST.json。没有建立新Git标签、提交或推送。

原PLC质量处理与平台/阶段缓存 → 逐日统计、地质时间准入及实际推进范围/前方20 m匹配 → 统一结构化信息和来源 → Planner → Generator → Editor → 规则检查及既有一次定向修订 → 规则通过后的图表、HTML/PDF及追溯。

不把历史候选的核验、工具Planner或安全修订策略拼进生产。当前检查和修订的局限仍保留；规则通过不是工程事实准确率。

## 实际整理

- 正式入口由318行的混合派发改为17行的单一委托，去掉`--profile portable`。未修改被委托的CLI、pipeline、writer、PLC算法或模型提示词。
- 五个旧独立日报入口全部移出：六章日报、旧三章日报、三章内容迭代、证据图独立日报、响应关系试验；另移出三个只用于历史结果的审计脚本。
- 整套research、历史接受报告、旧盘点/版本总结/大清单和论文草稿已外移，原相对结构保留。
- 旧测试依赖的五个辅助函数提取至`tests/report_regression_support.py`，无main和命令行入口；AST逐项与整理前相同。旧便携数据改为直接测试缓存读取和未发送请求，不再作为可运行的报告配置。
- README、技术说明书证据链接和组件说明统一到同一条路线；新增AGENTS.md和CURRENT_ROUTE.json，防止后续工作再次把候选当生产。
- 在用PLC缓存、地质数据库/注册资料、检索资源、本机模型缓存和共享模块保持必要位置；不强行重构包或移动配置。

## 项目外归档

本轮路径：`/Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis-archive/consolidation_20261104/`。

主批次15,408项文件/链接，共5,743,668,384字节（约5.74 GB），逐项复制校验后移出，归档SHA/链接目标核验无差异。另保存186份修改前源码及文档快照，保护已有未提交修改。新产生的运行缓存单列于post_validation_cache_manifest，不与研究实验合并计数。

本轮映射：archive_manifest.csv、archive_plan.json、archive_journal.jsonl；修改前快照：pre_consolidation_source及对应SHA清单。更早archive_manifest和冻结实验没有覆盖。文件原内容保留，旧位置不再声称有效；需要执行历史程序时按恢复指南在隔离工作区恢复完整依赖。

`.git`和`.env`原位保留；没有复制或显示密钥。没有删除研究资产，没有生成新的模型正文或PDF。

## 实际验证

|验证|真实结果|
|---|---|
|整理前原tests基线|450通过，5条既有SWIG告警，15.22秒|
|入口、缓存与历史辅助函数的定向回归|78通过，8.37秒|
|整理后完整tests|455通过，5条相同告警，10.57秒|
|测试数量变化解释|移出5项旧CLI help用例，新增10项单一路线边界/委托/参数测试；原功能断言及辅助函数回归保留，不是删除失败测试|
|错误profile参数|退出码2，拒绝创建输出目录；不能重新启用portable|
|2024-08-17真实离线准备|offline_prepared，64条事实，API_calls=0|
|业务Python与配置|对比修改前快照；业务模块Python及原配置未变，具体数量/SHA见manifest|
|五个测试辅助函数|逐函数AST一致|

完整测试JUnit在外部归档本层production_regression.xml。真实离线预检原输出已保存于本层offline_validation目录，准备成功不等于新增自然语言日报或工程验收通过。

实际命令：

```bash
/Users/zhaoxiaoda/miniconda3/envs/LLMenv/bin/python -B -m pytest tests -q -p no:cacheprovider --basetemp /tmp/tbm_consolidate_baseline_20261104_1354
/Users/zhaoxiaoda/miniconda3/envs/LLMenv/bin/python -B -m pytest tests/test_entrypoints.py tests/test_single_report_route.py tests/test_portable_dataset.py tests/test_integrated_reporting.py tests/test_three_chapter_report.py -q -p no:cacheprovider --basetemp /tmp/tbm_route_focused_20261104
/Users/zhaoxiaoda/miniconda3/envs/LLMenv/bin/python -B -m pytest tests -q -p no:cacheprovider --basetemp /tmp/tbm_route_final_20261104 --junitxml=/Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis-archive/consolidation_20261104/production_regression.xml
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 PYTHONDONTWRITEBYTECODE=1 /Users/zhaoxiaoda/miniconda3/envs/LLMenv/bin/python -B scripts/run_integrated_report.py --date 2024-08-17 --dry-run --output-dir /tmp/tbm_route_offline_20261104
```

## 保留的边界

共享包和上游数据工具仍在，但不作为另一套日报方法。历史研究材料可读且有SHA；归档脚本的旧绝对路径不会自动变得可执行，需恢复完整原结构。当前仅验收离线准备和既有回归，没有付费API调用、没有重新生成120/240份报告、没有证明所有日期均能输出或全部工程语义已正确。
