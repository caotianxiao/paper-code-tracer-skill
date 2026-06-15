# 搜索策略

## 关键词来源

为每个论文概念构造多组关键词：

- 论文原始术语：方法名、模块名、数据集名、指标名、算法名、缩写名。
- 代码命名变体：小写、snake_case、camelCase、PascalCase、缩写、单复数、连字符和下划线互换。
- 语义近义词：把论文术语转换成研究代码常见命名。
- 公式相关词：变量名、loss 名称、objective、score、probability、normalization、update rule、超参数名。
- 流水线相关词：stage 名称、CLI 参数、config key、YAML/JSON 字段名、README 中出现的命令。

## 常见语义映射

```text
retrieval  -> retrieve / search / index / query / corpus
rerank     -> ranker / scorer / score / topk / candidate
loss       -> criterion / objective / nll / ce / contrastive
encoder    -> backbone / model / network / embedder
decoder    -> generator / decode / lm_head
inference  -> predict / generate / decode / serve
training   -> fit / trainer / train_loop / run_train
evaluation -> eval / evaluate / benchmark / metrics / score
dataset    -> data / dataloader / loader / corpus / examples
planner    -> plan / policy / controller / agent
prompt     -> template / instruction / system_prompt / message
```

## 搜索顺序

1. 搜索论文中的精确方法名。
2. 搜索缩写、数据集名、指标名。
3. 搜索公式、loss、metric、score 和 update 相关名称。
4. 搜索 README 中的脚本名、命令行参数和 config 路径。
5. 搜索模型架构术语。
6. 搜索 config key、超参数名和 YAML/JSON 字段名。
7. 搜索语义变体和缩写。
8. 在命中文件附近继续追踪 class、function、import、call chain 和配置来源。

## 命令建议

优先使用 `rg`：

```bash
rg -n --hidden -g '!*.git/*' -g '!node_modules/*' -g '!__pycache__/*' "<term>" <repo_path>
rg -n --glob '*.py' "^(class|def) " <repo_path>
rg --files <repo_path>
```

如果 `rg` 不可用，使用系统命令或本 skill 的脚本：

```bash
python scripts/repo_inventory.py <repo_path> --max-depth 3
python scripts/symbol_index.py <repo_path>
python scripts/keyword_search.py <repo_path> --terms "Self-Refine" "self_refine" "refiner"
```

## 判断注意事项

不要因为名称相同就直接断定实现相同。确认候选位置后，检查调用路径、参数来源、输出流向、配置开关和 README 运行命令。论文中的一个模块可能被拆到多个文件；一个公式可能被向量化实现；一个算法框可能在代码中表现为 trainer、loop、callback、scheduler 的组合。
