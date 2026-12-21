# evals/ · campus-to-career 测试口径（适配版）

> 参考：agentskills.io《Evaluating skills》《Optimizing descriptions》《Best practices》、anthropics/skills `skill-creator`、NVIDIA SkillEvaluator、Claude Code `claude plugin eval`。
> 适配：c2c 是对话式决策 skill，不是文件产出型 skill；不依赖 Claude Code 专用命令，用通用 subagent 也能跑。

## 三层，互不替代

| 层 | 回答的问题 | 怎么跑 | 判什么 |
|---|---|---|---|
| 1 静态 lint | 结构/算数/措辞有没有坏 | 脚本一次跑完 | 权重合计 100、必填段、旧句=0、引用文件存在、description ≤1024、正文 ≤500 行 |
| 2 触发 | 该用它时是否会被选中 | `trigger-queries.json` 20 条，每条 3 次 | should_trigger 正向触发率 >0.5；负向触发率 <0.5；60/40 训练/验证切分 |
| 3 输出质量 A/B | 用了是否比不用好 | `scenarios.json`：with-skill vs baseline 双跑，盲评 + 断言 | 是否有判断/下一步/依据/推翻条件；有没有编数据；有没有暴露内部编号；是否越界 |

## 硬规则（来自官方 SOP，别省）

1. **盲评**：判卷不知道哪份是 with、哪份是 baseline；两份顺序每次对调。
2. **同变量**：同模型、同用户消息、同隐藏事实、同判卷 rubric；with 与 without 独立上下文。
3. **可验证断言优于主观评分**：能用脚本查的（内部编号、来源标签、四字段）不要靠 LLM 感觉。
4. **不补跑**：两边必须同轮跑完；失败/超时也算，不移出分母。
5. **hold-out 不提前看**：留出集只到最后跑一次；看过就失去验证意义。
6. **小样本不声称统计显著**：n<10 只报个案与失败点，不报"显著提升"。
7. **看轨迹，不只看终稿**：失败处在第几轮、问了几个问题、用户是否答得出下一步。
8. 迭代一次只改 1–3 处，改完重跑；同一用例结果波动 → 先查 rubric/指令歧义。

## 本仓库文件

- `trigger-queries.json`：20 条（10 正 / 10 近失误负例）
- `scenarios.json`：5 条核心场景（首轮消息 + 隐藏事实 + 判分重点）
- `state-grid.json`：状态网格（7 变量轴）+ 4 个未见状态采样（U1–U4）
- `rubric.md`：判卷 rubric 与断言
- `check_outputs.py`：属性检查脚本（四字段、内部编号、时间表、来源标签、列表项数、长度）
- （待补）`holdout.json`：留出集，测试者不提前读

## 不照搬的部分

- `claude plugin eval` / skill-creator 的 JSON 目录编排、timing.json、benchmark.json：可借格式，但 c2c 没有文件产物，先不搭重工程。
- NVIDIA 三层的沙箱/Harbor 实测、SkillSpector 全量安全扫描：发布前再跑；现在先做静态 + 触发 + 场景 A/B。
- "断言"不写成"回答要好"；必须可证据化（引用原文/字段齐全/来源有标签）。
