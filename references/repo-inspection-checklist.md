# 仓库检查清单

## 优先阅读

- `README.md`
- `docs/`
- `examples/`
- `configs/`
- `src/`
- 项目主 package 目录
- `train.py`
- `main.py`
- `run.py`
- `eval.py`
- `evaluate.py`
- `inference.py`
- `predict.py`
- `demo.py`
- `scripts/`
- `setup.py`
- `pyproject.toml`
- `requirements.txt`
- `environment.yml`

notebook 只有在明显承担主流程或 README 指向它时才重点阅读。

## 入口类型

优先找出：

- 训练入口
- 推理入口
- 评测入口
- 数据预处理入口
- 模型定义入口
- 配置文件入口
- 命令行接口
- demo 脚本

## 内容分类

核心实现通常包括：

- model / network / backbone
- algorithm / method / module
- trainer / training loop
- inference / generation / decoding
- evaluator / metric
- data processing / dataset / dataloader
- configuration
- loss / objective / criterion
- prompt / agent / planner / retriever / ranker / scorer

支持代码通常包括：

- logging
- file utils
- distributed training wrappers
- visualization
- experiment tracking
- generic helpers

默认不重点输出：

- tests
- toy examples
- CI/CD 配置
- packaging 文件
- license 文件
- generated files
- vendored dependencies
- static assets
- 文档页面
- 纯 demo 包装代码

## 主执行路径模板

优先从真实入口追踪：

```text
README command
-> train.py / main.py / run.py
-> argument parser
-> config loader
-> Dataset / DataLoader
-> Model / Pipeline / Agent
-> Trainer / inference loop / evaluator
-> loss / scorer / retriever / planner / metric
-> output / checkpoint / report
```

配置文件经常决定真正使用哪个类。追踪时同时检查默认参数、命令行覆盖、环境变量和 README 示例命令。
