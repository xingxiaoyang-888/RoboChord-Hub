# RoboChord 工作流社区

**分享你设计的具身智能体，让其他研究者能复现、修改和比较每一次决策。**

[English](README.md) · [框架主仓库](https://github.com/xingxiaoyang-888/RoboChord) · [投稿规范](https://github.com/xingxiaoyang-888/RoboChord/blob/main/docs/sharing.zh-CN.md) · [讨论区](https://github.com/xingxiaoyang-888/RoboChord/discussions)

## 从第一次对照实验开始

需要 Python 3.10 或更高版本和 Git。安装后，下面两条工作流在 CPU 上离线运行，无需模型权重或 API 密钥。

```bash
git clone https://github.com/xingxiaoyang-888/RoboChord-Hub.git
cd RoboChord-Hub
python -m pip install -r requirements.txt
robochord workflow official/feedback-sort/workflow.yaml --out runs/feedback
robochord workflow official/buffered-sort/workflow.yaml --out runs/buffered
```

打开两个目录下的 `seed-7.html`。对比第一次抓取时的动作队列。第一种设计会先读取抓取结果，再决定放置位置。第二种设计已经提前提交放置动作。最终动作相同，能根据反馈调整的时机却不同。

## 官方工作流

[参考数据集](https://huggingface.co/datasets/RoboChord/robochord-traces)收录了下列 8 个工作流的 11 条轨迹，其中 6 条来自符号桌面环境，5 条来自 MuJoCo。
想看机器人怎样运动，可以在 [Replay Lab](https://huggingface.co/spaces/RoboChord/RoboChord-Showcase) 里逐帧查看 4 段预先录制的 MuJoCo 实验。

| 工作流 | 观察重点 | 依赖 |
| --- | --- | --- |
| [抓取反馈分支](official/feedback-sort) | 何时直接执行规则，跳过模型调用 | core |
| [三步动作队列](official/buffered-sort) | 同一序列的决策边界如何变化 | core |
| [System 2/1/0](official/multirate-sort) | 目标更新与动作缓存如何协作 | core |
| [逐步堆叠](official/stack-stepwise) | 从双指接触到方块落稳 | sim |
| [分批堆叠](official/stack-chunked) | 保持同样的十五步动作，改变模型调用频率 | sim |
| [插销装配](official/insert-peg) | 下降前对齐，释放后检查支撑 | sim |
| [Fetch 多频率控制](official/fetch-control) | 两次目标更新之间的反馈控制 | sim |
| [零件分类](official/sort-parts) | 两个物体的搬运顺序与最终位置 | sim |

运行物理仿真前执行 `python -m pip install -r requirements-sim.txt`。
两份依赖文件固定到同一个框架提交。用 `python tools/reproduce.py core` 和
`python tools/reproduce.py sim` 复核官方实验，用 `python tools/check.py` 静态检查所有投稿。

## 分享一个设计

1. 在 [RoboChord-Hub](https://github.com/xingxiaoyang-888/RoboChord-Hub) 创建自己的 Fork。选一份现有配置，改变一个可解释的设计选择。
2. 按[投稿指南](CONTRIBUTING.md)运行 `robochord share init`。在 `community/<id>/` 下提交 `card.json`、`workflow.yaml`、`README.md`。
3. 记录运行条件、对照组、值得查看的一步和局限。沿用他人的设计时填写 `derived_from`，保留原作者署名。
4. 执行 `robochord share check community/<id>` 和 `python tools/check.py`，再发起 Pull Request。自动检查不会执行投稿者的工作流。

可复现的失败也欢迎投稿。[展示作品](https://github.com/xingxiaoyang-888/RoboChord/discussions/categories/show-and-tell) · [研究交流](https://github.com/xingxiaoyang-888/RoboChord/discussions/categories/general) · [提出需求](https://github.com/xingxiaoyang-888/RoboChord/discussions/categories/ideas) · [模型与数据集合集](https://huggingface.co/RoboChord)
