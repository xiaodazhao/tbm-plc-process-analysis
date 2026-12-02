# 当前系统结构

## 只有一条正式日报路线

`scripts/run_integrated_report.py → tbm_process.engineering_reporting.cli.main → pipeline.run`。
入口已去掉portable派发，旧六章、证据图独立日报、三章迭代和响应试验入口均已外移。唯一方法解释见根目录`PROJECT_TECHNICAL_GUIDE_FOR_PAPER.md`，机器可读登记见`CURRENT_ROUTE.json`。

## 数据流

1. 上游数据整理：读取既有质量控制、修复映射、运行平台与阶段结果，不重复跑329天。
2. `pipeline.prepare`：逐日PLC统计、窗口和区段响应，地质时间准入、实际施工范围与前方20 m空间匹配，组织来源及设计参考、气体。
3. `pipeline.generate`：精简写作视图、Planner及计划检查、Generator、Editor、正文检查，必要时执行已有的一次定向修订并复查。
4. `rendering.render_report`：使用同一事实包及正文生成固定图表、HTML/PDF和来源索引。当前主线仍有规则阻断，不保证所有日期都输出。

## 保留共享组件的原因

`reporting`、`reporting_v2`、`final_reporting`、`evidence_graph`等包含当前调用或回归所需函数，不能因名称像旧版本便移走。它们是同一链路的组件，不是可选系统。组件内未被主线调用的函数不计为当前方法能力。

根目录`run_analysis.py`与`scripts/run_current_analysis.py`是上游分析入口，地质build/query/serve是数据工具，不是竞争的日报生成流程。

## 版本边界

未合并freeze2、closeout、maintenance或工具Planner候选。历史实验源码、配置与成绩保持不变，位于外部归档，仅作复现证据。当前业务源码与配置SHA保持本轮收拢前值；精确范围见根目录收拢报告。规则一致性不等于独立语义正确。
