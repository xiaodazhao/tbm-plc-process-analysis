# 实验与正式路线的边界

当前正式方法只有根目录README与技术说明书描述的一条。下面列出的是研究证据，不是可选生产版本；不得将各候选的功能拼成已经部署的系统。

## 论文资料

本轮完整移至同级外部目录：
`/Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis-archive/consolidation_20261104/project_assets/research/`。

|原相对目录|用途|
|---|---|
|`research/experiments/60day_extension_v1`|原30天加新30天、A/B/C/D共240份正文与PDF，调用及失败原记录|
|`research/experiments/b60_failure_audit_v1`|60天B失败审计与所有组统一离线诊断，不覆盖原成绩|
|`research/experiments/e5_metadata_ablation_v1`|12天2×2元数据/指令消融|
|`research/paper_experiment_validation_v2`|E1—E6统一证据、统计、图表及待人工材料|
|`research/engineering_validation_final_v1`|原PLC独立分级核查、人工效率任务与本地评价工具|
|`research/chapter4_advisor_review_v1`|给论文作者的实验设计、真实结果及图表索引|
|`research/paper_final_handoff`|此前技术交接及显示范围局部修复记录，不能覆盖当前入口政策|
|`research/paper_writing_materials_60day_v1`|当时整理的材料副本，保留原样，不作为另一个当前方法说明|

更早冻结材料位于：
`/Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis-archive/historical_experiments/experiments/`：freeze2、verification、closeout、maintenance、24天工具选择与12天模板比较，原结果不变。

## 当前保留的离线审计

`experiments/paper_chapter4_evidence_audit_v1/`仍在原位，保存30天事实及来源审计、图表和42条待人工核查。它不代替后续60天统计，也不是生成系统的第二条路线。

## 评价边界

自动PASS不等于事实准确率；必要信息和来源语义不能仅按ID数量判断。B的合同诊断是事后离线口径，不是改写历史成绩。D包含编辑及检查/修订，不等同只增加Revision。人工评价未完成的项目继续留空，不声称LLM规划、模板或后处理的专业质量优势已被证明。

历史运行脚本可能依赖原绝对路径及parents定位，不能直接在归档位置执行并宣称可复现。读取结果可直接打开；运行时按根目录恢复指南在隔离工作区恢复，禁止覆盖当前生产文件。
