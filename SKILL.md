---
name: paper-code-tracer
description: 当用户提供计算机论文、论文片段、arXiv/DOI/PDF、GitHub 仓库或本地 research codebase，并要求根据论文中的方法、算法、公式、模型、训练流程、推理流程、评测流程、系统设计或核心创新点去源码中定位对应工程实现、解释调用链或比较论文与代码差异时，使用这个 skill。
---

# 论文-源码实现追踪

## 目标

根据一篇计算机领域论文及其对应代码仓库，建立“论文方法”到“源码实现”的证据映射。最终回答要帮助用户理解：

- 论文核心方法分别在哪些源码文件中实现。
- 关键类、函数、脚本、配置、命令行入口分别对应论文中的哪些模块。
- 哪些代码是核心实现，哪些只是测试、样例、包装、工具或基础设施。
- 源码实现相对论文描述是否存在简化、扩展、遗漏或工程化改写。

## 默认工作流

除非用户明确缩小范围，按这个顺序执行：

1. 提取论文中的方法清单：优先阅读 Abstract、Introduction、Method、Algorithm、Equations、Architecture/System Design、Experiments 和 Appendix。记录论文位置、方法名称、关键词、预期代码形态。
2. 构造源码搜索词表：不要只搜论文原词，同时生成小写、snake_case、camelCase、缩写、单复数、连字符/下划线、近义词、公式变量、config key 和 README 命令参数。
3. 先看仓库结构：优先检查 `README.md`、`docs/`、`configs/`、`src/`、主 package、`train.py`、`main.py`、`run.py`、`eval.py`、`inference.py`、`predict.py`、`scripts/`、`pyproject.toml`、`setup.py`、依赖文件和明显承载主流程的 notebooks。
4. 从入口追踪到核心实现：从 README 命令、入口脚本、参数解析、配置加载、数据构建、模型构建、训练/推理/评测循环一路追到论文核心方法调用。
5. 建立证据映射：每个核心概念至少给出论文位置、源码位置、类/函数/脚本/配置名、对应理由、关键参数或逻辑、调用路径、置信度和不确定点。
6. 比较论文与源码：检查算法步骤、模块覆盖、可选配置、默认超参数、数据预处理、指标定义、公式实现、工程细节、额外 baseline 或 ablation 分支。
7. 过滤无关输出：默认少输出 tests、toy examples、CI/CD、packaging、logging wrapper、纯可视化脚本、通用工具、lock file、vendored dependencies 和无关 baseline。

## 仓库检索

优先使用 `rg` 和脚本辅助检索；如果 `rg` 不可用，再使用系统自带搜索命令。

推荐先运行：

```bash
python scripts/repo_inventory.py <repo_path> --max-depth 3
python scripts/symbol_index.py <repo_path>
python scripts/keyword_search.py <repo_path> --terms "method name" "loss" "metric"
```

这些脚本只负责机械检索和整理，不能替代最终语义判断。命中文件后继续追踪：

- 它被谁调用。
- 它调用了谁。
- 参数来自哪里。
- 输出流向哪里。
- 是否由 config 控制启用。
- 是否出现在 README 推荐命令中。

## 置信度标准

- 高：名称高度匹配，并且代码行为与论文描述一致。
- 中：名称不完全一致，但调用路径和行为明显对应论文方法。
- 低：只有间接证据，或者只找到部分实现。
- 未找到：搜索了合理关键词和路径，但没有找到可信实现。

## 按需读取的参考文件

- 关键词构造和启发式搜索细节：`references/search-strategy.md`
- 论文各章节提取清单：`references/paper-section-checklist.md`
- 仓库结构检查清单：`references/repo-inspection-checklist.md`
- 默认回答模板：`references/output-template.md`

## 外部资料

对于经典论文、复杂仓库或命名不直观的实现，可以查找官方项目主页、官方文档、作者博客、维护者 GitHub issue/discussion、高质量复现笔记、课程讲义或代码走读文章。外部资料只作为辅助线索；最终结论必须以论文原文和仓库源码为主要依据，并在回答中说明外部资料的辅助性质。
