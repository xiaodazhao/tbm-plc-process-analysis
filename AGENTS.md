# 本仓库后续工作的唯一口径

1. 首先阅读README.md、CURRENT_ROUTE.json和PROJECT_TECHNICAL_GUIDE_FOR_PAPER.md。它们对应当前唯一正式路线，不得另起版本菜单。
2. 唯一用户日报入口是scripts/run_integrated_report.py，进入engineering_reporting.cli.main和pipeline.run。上游数据工具、共享组件、测试夹具不算其他日报路线。
3. 禁止重新加入--profile portable或恢复旧六章/三章/证据图独立生成入口。更换正式方法或合并候选必须由用户明确要求，不能借整理文件偷偷执行。
4. 历史研究完整保留在同级tbm-plc-process-analysis-archive。研究结果是证据，不是当前功能；未合并的修复、Agent或工具Planner不得写成已部署。
5. 实际推进范围来自有效PLC；前方范围单独确定。固定10m单元/ConstructionStateCell不作为当前方法口径。预测、施工观察、设计参考必须区分。
6. 不因文件夹名称旧而删除在用共享模块或experiments中的PLC缓存；先追调用和路径依赖。不要搬原始资料、地质数据库、本机检索缓存、.env或.git。
7. 不改历史成绩、请求响应及人工空白结果。规则PASS、SHA、单元测试和PDF生成都不等于工程事实准确率。
8. 整理任务不得自动调用API、生成日报、全量处理329天、提交或推送Git。代码改动须有明确必要性和相关回归，保护既有未提交修改。
9. 只以实际执行代码描述能力，不把论文草稿或外部历史说明当实现。事实未知、语义未证实应明确说明，不能补造。
10. 当前精确收拢范围与测试见ROUTE_CONSOLIDATION_REPORT.md；若变更影响技术说明书或登记，必须同步，避免再次出现多个口径。
