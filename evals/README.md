# evals/ — 评测说明与复现 SOP（v3.9.0）

核心纪律来自官方规范与评测文献（完整出处见 `docs/methodology.md` 第三节）：

1. **对照基线用旧版快照，不只比裸模型**：证明「新版比上一版好」要用 `git archive <上一版tag>` 导出旧目录，让新版与旧版跑**同一套 prompt**。
2. **硬指标脚本判，主观好坏 pairwise 盲评**：脚本 PASS/FAIL 只作前置门禁，不给盲评加分；主观好坏用 pairwise + 位置互换消除偏见。
3. **单轮看判断，多轮看记性**：必须测第 2、3 轮是否重复提问、是否接住半句回答、是否越聊越长。
4. **冻结后才碰 holdout**：`holdout.json` 在迭代期间禁止用于调规则，版本冻结后只跑一次；跑完再改规则则需另建新 holdout。

## 文件清单

| 文件 | 用途 |
|---|---|
| `check_outputs.py` | 确定性断言：查 `【】` 标签、外露 `[规则]` 类标签、内部编号/路径、元解释与口头禅、排日程、字数门禁（默认 520 去空白字符，可用 `--max-len` 调整）、任务参数复述；`--multi <dir>` 检查多轮 `*-t1/t2/t3.md` 的篇幅膨胀率（≤1.3）与相邻回复 3-gram Jaccard 相似度（<0.35） |
| `rubric.md` | 盲评 rubric（一票否决 F1–F6 + 5 维体验/决策分 + 位置互换纪律） |
| `scenarios.json` | 单轮回归集（含 v3.9.0 真实反馈沉淀的 R1–R4 及边界场景 S3–S5） |
| `multi-turn-scenario.json` | 3 轮多轮测试的 persona、隐藏事实、模拟器反应规则与多轮断言（可复现） |
| `holdout.json` | 留出集 H1–H4（收支底线、半小时面试急救等），**冻结后只跑一次** |
| `trigger-queries.json` | 触发测试（10 正例 + 10 近失误负例） |

## 复现 SOP

1. **准备旧版快照**：`git archive <上一版tag或HEAD> | tar -x -C <目录>/old_skill`。
2. **跑单轮**：每个场景给新版/旧版各开一个独立 agent；明确忽略系统里其他已安装 skill（含同名安装副本、`decision-protocol` 等），只读指定目录的 `SKILL.md`。离线测时声明不联网、不跑爬虫、不写记忆、不改 skill 文件。产出正文只写回复本身，存 `<case>-new.md` / `<case>-old.md`。
3. **脚本门禁**：`python evals/check_outputs.py <目录> --max-len 520`；多轮跑 `python evals/check_outputs.py --multi <目录>`。不过就修 skill 源文件再重跑该场景，**绝不手改测试产物或放宽脚本迎合长文**。
4. **位置互换盲评**：同一对输出派**两个独立无记忆**的 judge agent，一个 A=new/B=old，另一个 A=old/B=new（放进匿名目录，judge 不知道文件名映射，也不知道哪份是新版）。明写「篇幅与格式不加分，禁止用更全面/更详细作理由，冗余复述与公文腔减分」。两次都指向同一真实版本才算胜，否则 `tie`，同时统计顺序翻转率。可用「灌水对照」（同义扩写 1.8 倍）抽查尺子是否仍吃长度。
5. **多轮测试（严格用持久会话 resume）**：新版/旧版各起一个助手会话，只给各自 `SKILL.md` 路径，用 `resume` 延续记忆；各配一个独立用户模拟器会话（只给 `multi-turn-scenario.json` 的 persona 与隐藏事实）。第 1 轮固定用 `opening_message`，之后主控原样传话 3 轮。模拟器输出台词与最后的【复盘】分开。测完跑多轮脚本门禁 + 独立盲评。
6. **触发测试**：只看 frontmatter 的 name/description 是否触发。20 条各跑 3 次取多数票；修改 description 按 60% train / 40% held-out 分开评估，防词表过拟合。
