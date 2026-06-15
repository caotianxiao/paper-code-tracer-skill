# 论文信息提取清单

## Abstract / Introduction

- 主问题和主贡献是什么。
- 论文声称新增了哪些模块、算法、训练目标或系统组件。
- 是否出现方法缩写、数据集名、指标名或官方代码命名线索。

## Method / Approach / System Design

- 核心模块有哪些，模块之间的数据流是什么。
- 每个模块可能对应代码中的 class、function、script、config、prompt template、trainer、evaluator 还是 dataset。
- 是否有可选分支、变体、ablation 模块或多阶段流程。

## Algorithm

- 输入、输出、循环变量、更新规则、停止条件。
- 打分函数、采样策略、选择策略、排序逻辑。
- 哪些步骤可能在训练循环、推理循环、callback 或 scheduler 中实现。

## Equations

- loss、objective、score、probability、normalization、regularization、update rule。
- 公式变量和超参数名称。
- 公式是否可能被向量化、近似、合并或拆分到多个函数。

## Architecture / Framework Figures

- 图中的模块名称、箭头方向、输入输出对象。
- 模型组件、检索组件、重排组件、规划组件、评测组件。
- 是否存在论文图中有但代码中可能配置关闭的模块。

## Experiments

- 数据集、划分方式、预处理。
- 训练设置、默认超参数、batch size、learning rate、epoch、optimizer。
- 评测指标、baseline、ablation、推理参数。
- README 或配置文件中是否能找到对应运行方式。

## Appendix

- 伪代码、实现细节、prompt 模板、超参数表。
- 额外实验分支、数据处理细节、模型尺寸或训练资源。
- 与源码命名更接近的术语。
