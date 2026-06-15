# Paper Code Tracer Skill

一个用于 **论文方法到源码实现追踪** 的中文 Agent Skill。

当用户提供一篇计算机领域论文及其对应的 GitHub 代码仓库时，本 skill 用于指导智能体根据论文中的方法、算法、公式、模型结构、训练流程、推理流程和评测流程，在源码中定位对应的工程实现位置。

## 适用场景

本 skill 适合用于以下任务：

* 根据论文方法部分查找对应源码实现。
* 根据论文 Algorithm、公式、图表或模块名定位代码。
* 阅读论文官方代码或第三方复现代码。
* 梳理 research codebase 的核心执行流程。
* 比较论文描述和源码实现之间的差异。
* 判断仓库中哪些代码是核心实现，哪些只是测试、样例、工具或基础设施。
* 帮助快速理解一篇经典论文的工程实现结构。

典型使用场景：

```text
这篇论文和 GitHub 仓库给你，帮我找论文里的方法在代码里哪里实现。
```

```text
帮我根据论文 Algorithm 1 找对应源码。
```

```text
论文里说用了 retrieval + rerank，这两个模块在源码里怎么对应？
```

```text
帮我读一下这篇论文的官方代码，告诉我训练和推理流程在哪里。
```

## Skill 能力概览

该 skill 会指导智能体完成以下流程：

1. **阅读论文并提取方法清单**

   * 关注 Abstract、Method、Algorithm、Equation、Architecture、Experiments 和 Appendix。
   * 提取论文中的核心模块、算法步骤、公式、训练设置、评测指标和超参数。

2. **构造源码搜索词表**

   * 根据论文术语生成代码命名变体。
   * 包括原始术语、snake_case、camelCase、缩写、语义近义词和配置字段名。

3. **clone 并检查 GitHub 仓库**

   * 将代码 clone 到本地，方便检索源码。
   * 优先检查 README、src、configs、scripts、train/eval/inference 等入口。

4. **启发式搜索源码实现**

   * 结合关键词搜索、目录结构分析、入口脚本追踪和调用链分析。
   * 不只依赖精确字符串匹配，考虑研究代码中的改名、缩写和工程封装。

5. **从入口追踪到核心实现**

   * 从 README 命令、训练脚本、推理脚本、评测脚本出发。
   * 追踪配置加载、模型构建、数据处理、训练循环、核心方法调用和结果输出。

6. **建立论文概念到源码证据的映射**

   * 输出论文概念、论文位置、源码文件、类/函数/配置、实现作用和置信度。
   * 尽量给出调用链和关键实现说明。

7. **过滤无关代码**

   * 默认不重点输出 tests、examples、CI、packaging、logging、通用工具函数等内容。
   * 只在这些内容直接解释论文方法运行方式时才纳入分析。

8. **必要时参考外部解析**

   * 对经典论文或复杂仓库，可以查找官方文档、作者博客、复现笔记、技术博客和社区代码走读文章。
   * 外部资料只作为辅助线索，最终结论仍以论文原文和源码为准。

## 推荐目录结构

```text
paper-code-tracer/
├── SKILL.md
├── references/
│   ├── search-strategy.md
│   ├── paper-section-checklist.md
│   ├── repo-inspection-checklist.md
│   └── output-template.md
└── scripts/
    ├── repo_inventory.py
    ├── symbol_index.py
    └── keyword_search.py
```

其中，最小可用版本只需要：

```text
paper-code-tracer/
└── SKILL.md
```

## 安装方式

### 方式一：复制到 Claude Code skills 目录

如果你使用 Claude Code，可以将该 skill 复制到本地 skills 目录：

```bash
mkdir -p ~/.claude/skills
cp -r paper-code-tracer ~/.claude/skills/
```

然后在 Claude Code 中使用：

```text
/paper-code-tracer
```

或者直接用自然语言触发：

```text
帮我根据这篇论文和 GitHub 仓库，找出论文方法对应的源码实现。
```

### 方式二：从 GitHub 克隆

```bash
git clone <your-repo-url>
cd <your-repo-name>
```

然后将 `paper-code-tracer` 目录复制到对应 Agent 支持的 skills 目录中。

## 使用示例

用户输入：

```text
论文：https://arxiv.org/abs/xxxx.xxxxx
代码仓库：https://github.com/xxx/xxx

请帮我找出论文中的核心方法在源码中哪里实现，尤其关注 Algorithm 1 和训练流程。
```

智能体应输出类似结构：

```markdown
# 论文方法到源码实现映射

## 1. 总体结论

核心方法主要实现于 `src/model/` 和 `src/trainer/`，训练入口位于 `train.py`，配置由 `configs/default.yaml` 控制。

## 2. 核心方法映射表

| 论文概念 | 论文位置 | 源码位置 | 实现作用 | 置信度 |
|---|---|---|---|---|
| Algorithm 1 | Section 3.2 | `src/algorithm/search.py` | 实现候选路径搜索流程 | 高 |
| Scoring Function | Eq. 4 | `src/model/scorer.py` | 计算候选得分 | 中 |
| Training Objective | Eq. 7 | `src/losses/objective.py` | 实现训练损失 | 高 |

## 3. 主执行路径

`README command` → `train.py` → `config` → `Trainer` → `Model` → `core algorithm` → `metrics`

## 4. 关键实现说明

说明每个核心模块如何对应论文描述。

## 5. 论文与源码差异或不确定点

列出实现中简化、扩展、遗漏或尚未确认的部分。

## 6. 非核心代码

说明哪些目录主要是 tests、examples、utils 或 packaging，因此没有重点展开。

## 7. 建议阅读源码顺序

给出推荐阅读顺序。
```

## 输出格式要求

默认输出应包含：

* 总体结论
* 核心方法映射表
* 主执行路径
* 关键实现说明
* 论文与源码差异
* 非核心代码说明
* 推荐源码阅读顺序

回答应尽量包含：

* 精确文件路径
* 类名
* 函数名
* 配置文件名
* 命令行入口
* 调用链
* 置信度
* 不确定点

避免：

* 只总结论文，不映射代码。
* 只列文件，不解释对应关系。
* 把所有搜索结果都贴出来。
* 过度关注 tests、examples、CI、packaging。
* 因为名称相同就直接断定实现相同。
* 忽略 README 命令。
* 忽略 config 文件。
* 忽略论文 appendix 中的实现细节。

## Skill 设计原则

本 skill 的核心思想是：

```text
论文概念 → 搜索词表 → 仓库结构 → 执行入口 → 调用链 → 源码证据 → 置信度判断
```

它不是一个普通的论文总结 skill，而是一个面向工程实现定位的源码追踪 skill。

相比直接让智能体“读论文和代码”，本 skill 会强制智能体：

* 先抽取论文方法清单。
* 再构造多种代码搜索词。
* 再从仓库入口和调用链定位实现。
* 最后用证据表格输出论文方法和源码之间的映射关系。

## License

可以根据你的仓库需要选择许可证。

如果只是个人学习和分享，可以使用 MIT License。

