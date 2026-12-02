# 项目外归档查找与恢复

归档根：`/Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis-archive/`。

## 查找原路径

1. 更早整理：根目录`archive_manifest.csv/json`，保留其历史内容，不覆盖。
2. 本轮收拢：`consolidation_20261104/archive_manifest.csv`及`archive_plan.json`，逐文件记录原路径、新路径、字节数、SHA；符号链接记录原目标。
3. 本轮更新前源码与文档：`consolidation_20261104/pre_consolidation_source/`和对应清单。包含原有未提交源码状态，不含.env、.git或密钥内容。

本轮资产位于`consolidation_20261104/project_assets/`，原相对目录不变，包括research、旧outputs、旧scripts和旧根目录文档。旧归档与本轮归档分开，未混合实验。

## 核验本轮归档

```bash
python3 /Users/zhaoxiaoda/Desktop/tbm-plc-process-analysis-archive/consolidation_20261104/consolidate.py verify
```

文件先复制并核对SHA，再移出原位置；有碰撞、空间不足、源文件变化或校验失败便停止。日志保存COPY_VERIFIED状态；中断后同一archive命令可核验并续做，不覆盖不同内容。符号链接保留原链接文字，位置相关链接可能需恢复到原结构才能使用。

## 恢复原则

**不要把旧路线恢复到当前正式目录后继续当默认使用。** 应在项目外建立隔离复现工作区，按original_path相对项目根的路径复制回文件，同时恢复所需源码、配置、共享输入和链接目标。先验证归档SHA，目标存在时拒绝覆盖，恢复后再次验SHA。移动前后工程文件内容不应变化。

历史程序常用旧绝对路径和parents[]找项目根。仅复制某个py到新位置不保证能运行。需原路径时，先按原清单核对完整依赖，再在明确隔离条件下恢复；不能修改冻结结果以绕过路径。

更早归档的恢复程序仍在`consolidation_20261104/project_assets/research/project_organization/organize_project.py`，但其ROOT随位置改变；不可直接从归档位置启动，应先连同完整依赖恢复到其原结构。手动查找不依赖该程序。

.env、.git、原始数据、本机模型缓存均保持原位；本轮不复制密钥。人工盲评映射随完整研究包保存，不能作为评价者材料公开。
