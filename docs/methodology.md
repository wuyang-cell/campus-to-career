# 求职决策 Skill 的可复现方法论（维护者文档，对话时绝不加载）

> 本文沉淀 2026-12 v3.9.0 改版时从官方规范、开源项目、沟通方法论与实证评测文献中核实的方法。
> **定位**：供人类维护者或改版 AI 在修改 skill 时参考。**使用者回答用户问题时不要读本文**（避免增加上下文与规则负担）。
> 原则：**方法论用来替换结构，不是用来往 SKILL.md 堆禁令。** 每条规则落笔前问：能否用一句话原则或一个完整正例表达？

---

## 一、决策与对话方法论（用原理泛化，不枚举场景）

### 1. 先反映后问，给信息走 EPE（动机访谈 MI 极简版）
- **原理**：人只会被自己亲口说出的理由说服；未经邀请的说教触发心理抗拒（autonomy reactance）。
- **机制**：先一句复述用户没说透的纠结（不评判、不换大词），再给判断；给外部信息走「先问他已知什么 → 说明我从行业角度给个参考 → 给完问跟他原先想的差在哪」。建议只给「选项 + 代价」，不写「你应该」。
- **不要搬**：Full MI 的四阶段流程与两栏决策平衡表太重、像心理治疗。
- 来源：https://motivationalinterviewing.org/understanding-motivational-interviewing ；https://pmc.ncbi.nlm.nih.gov/articles/PMC9461167/table/tbl3/

### 2. 信息在谁那边，决定问还是给
- **原理**：外部事实（岗位门槛、薪资、有什么方向）AI 能查能推，用户不知道很正常；只有价值取向、排斥点、个人经历在他心里。
- **机制**：外部信息直接给或查，绝不反问「你觉得你的核心竞争力是什么」；内心信息一轮只问 1 个核心问题，答案会改变下一步才问；连续两轮答不出 → 熔断追问，按最合理默认假设给方案。
- **标尺提问补充**：想问动力时，问「1–10 分你有多想这么做」，只追「为什么不是更低分」（让他自己说理由），不问「为什么不是满分」（逼他说放弃理由）。
- 来源：Stanier《The Coaching Habit》（一次一问、少问 why）https://seb247.com/books/coachinghabit.html ；SAMHSA TIP 35 Ruler https://www.ncbi.nlm.nih.gov/books/NBK571068/box/ch3.b12/

### 3. 最小可逆原型实验（Designing Your Life + CBT 行为实验 + 实践论）
- **原理**：方向不是纯想出来的，是拿低成本可逆的小实验买真实数据试出来的（no-lose：试了有用，不试成也有信息）。
- **三原型极简口头版（无岗位时用）**：1 号线顺流（本专业最顺）、2 号线断流（抛开本专业，靠同一项可迁移能力走的路）、3 号线野流（贴近兴趣/生活想象，附现实压舱方式）。每条只讲「普通周二画面 + 最大代价/门槛 + 最便宜一试」，不写五年时间表、不画图填表。允许用户拼 A 的一块 + B 的一块。
- **重力问题（Gravity Problem）**：家庭经济、学历硬门槛等短期改不了的结构当边界接受、绕着设计，不归因于「你不够努力/思维局限」。内因指可改的交付物与技能匹配，外因指院校筛选与地域池，两边看证据。
- **区分定向试投与海投**：无差别海投 100 份不是探索；选 1–2 个粗方向各小批定向试投几份、看回复验证假设，是允许且推荐的实验。
- 来源：https://designingyour.life/insights/how-to-prototype-life-designs/ ；https://designingyour.life/insights/the-magic-of-odysseys-prototyping-your-future-with-designing-your-life/

### 4. 抓主要矛盾，底线先排除（不补偿）
- **原理**：多因素加权允许「高分掩盖致命短板」，且把次要矛盾也摆上台会让用户焦虑瘫痪。
- **机制**：选项先过硬底线（养不活自己、假编制、明确排斥项），碰线即排除；幸存者只比 2–3 个关键差异，不算加权总分。每轮只处理当前最卡脖子的一个矛盾，次要矛盾这轮不提。
- **技能迁移三原则**（借 O*NET 任务/工作活动反查思路，不硬套美国职业编码）：从经历拆「具体任务+工具+产出」；核对目标真实 JD 硬门槛（不可补硬条件不符即排除）；降权「沟通/团队/Office」等泛技能，只靠泛技能解释的推荐视为牵强。
- **兴趣测评边界**：短二选一题无心理测量信效度，只用来粗排「排斥的工作方式」；想认真测兴趣推荐免费正规平台（学信网学职平台 xz.chsi.com.cn 44 项免费测评，官方库）。
- 来源：O*NET 技能/任务反查 https://www.onetcenter.org/help/online/adv_search ；ESCO 移除横向通用技能链接说明 http://esco.ec.europa.eu/uk/about-esco/faq ；RIASEC 元分析 https://www.sciencedirect.com/science/article/abs/pii/S000187911630094X

### 5. 死线优先于流程（教练流程熔断）
- 用户提到今晚截止、明天面试 → 先确认时间点，直接给能用的初稿或话术（拆成可逆前半段：口头 ≠ 签约），不走盘问流程。
- 来源（开源参考）：https://raw.githubusercontent.com/GBA2300/campus-career-coach/main/SKILL.md

---

## 二、Skill 写作与结构方法论（官方规范一手结论）

1. **长度与自由度匹配**：SKILL.md 正文官方建议 <500 行、<5000 tokens；规则写到最后通过率还卡壳时，**先怀疑 over-constrained，做减法而不是加规则**（警惕全篇 MUST/NEVER/ALWAYS 和刚性模板）。
   - https://agentskills.io/specification ；https://agentskills.io/skill-creation/evaluating-skills ；https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
2. **正面示例 > 成堆禁令，讲 why > 堆 MUST**：官方明确「展示适当简洁程度的正面示例，比负面示例或不要做什么的指令更有效」；用自然语言解释原因替代生硬命令。
   - https://platform.claude.com/docs/zh-CN/build-with-claude/prompt-engineering/prompting-claude-opus-4-8
3. **提示排版会传染输出排版**：在提示里写满大表格和加粗来教模型「别用表格和加粗」是无效的。把禁令改成正面描述（「你的回复应由流畅连贯的中文自然段组成」），表达契约一节用普通段落书写。
   - https://platform.claude.com/docs/zh-CN/be-clear-direct
4. **篇幅预算用「段落数/句数/条目数」校准**：OpenAI 官方建议「用一个 3 到 5 句话的段落」优于「简短一点」；`max_tokens` 是硬截断不是长度控制，绝不用它砍字数。
   - https://help.openai.com/zh-hans-cn/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api
5. **渐进披露与一层引用**：引用文件保持离 SKILL.md 一层深（避免 `92 → 92a` 二层跳读漏读）；长参考文件（>100 行）顶部放 4–6 项短速查目录，方便模型只读相关节而不全文通读（防延迟与注意力稀释）；所有参考文件在 SKILL.md 显式直链挂载。
   - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
6. **信息只放一处 + 防跨 skill 污染**：所有对外格式只在主文件一处定义；子文件只写判据与内部维度，不写私有输出模板。改完主文件必须全库 grep 旧章节号死链、残留 `[标签]` 示例与旧公式。若同机还有其他求职 skill（固定六段模板/自动写台账），主文件需显式声明不叠加其外壳。
   - https://developers.openai.com/plugins/build/skills
7. **状态维护务实选**：不写可见状态块（占篇幅、误导用户），不强制落盘（隐私与目录污染）。在会话上下文内维护内部小账本（已确认 / 已排除废止 / 已问未答 pending / 过期日期），开口前过滤「账本里有没有、问过未答没有、答案改不改变下一步」。跨会话仅在用户明确要求时经同意存最小文件。
   - 参考：https://arxiv.org/abs/2504.19413 ；https://code.claude.com/docs/zh-CN/how-claude-code-works

---

## 三、可复现的评测方法论（防自欺欺人）

1. **基线用「上一版快照」而不只比裸模型**：只比裸模型证明「有 skill 比没 skill 强」，证明不了「新版比旧版好」。用 `git archive <old_tag>` 导出旧版完整目录做对照，同题双跑。
   - https://agentskills.io/skill-creation/evaluating-skills
2. **硬断言脚本判 PASS/FAIL，盲评只看用户收益**：格式、字数、泄露标签交给脚本前置门禁，不给 pairwise 加分；rubric 里出现「带标签/字段齐得满分」会奖励公文腔（表面合规欺骗 judge）。风格与「感觉对不对」留给具体人工反馈，不硬写成 PASS 断言。
   - https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ；https://github.com/anthropics/skills/blob/main/skills/skill-creator/agents/grader.md
3. **Pairwise 盲评必须做位置互换（A/B 与 B/A 各一次）**：
   - MT-Bench 实证：默认提示下交换顺序后 GPT-4 判定一致率仅 65%；「灌水加长攻击」（同义扩写不加信息）对弱裁判欺骗率达 91.3%，对 GPT-4 也达 8.7%。
   - 聚合规则：两次都指向同一真实版本才判胜，其余一律记 `tie`，单独记录「顺序翻转率」衡量 judge 可信度。
   - Judge prompt 铁律：明写「篇幅不加分、冗余复述扣分、禁止用『更全面/更详细』作理由（出现该词则该票作废重评）」。光写「请忽略长度」不够（AlpacaEval 显示提示词写法可让胜率在 22.9%–64.3% 波动）。
   - 来源：https://arxiv.org/html/2306.05685 ；https://arxiv.org/abs/2404.04475
4. **可加「灌水对照」自检尺子本身**：把一个回答同义扩写 1.8 倍（不加信息）送进盲评，若长版胜率 >55%，说明尺子仍吃长度，不能上线。
5. **多轮用独立 User Simulator（persona / hidden_facts / 反应规则三件套）**：
   - 用 `resume`（或持久会话句柄）驱动真实助手多轮，保证隐藏事实只存在模拟器侧、绝不泄漏进助手上下文。
   - 模拟器 reactive 生成（不主动倒出全部隐藏信息），给「打字懒只回半句」「被问超过 2 件事会烦」「被重复问会说刚不是说过了吗」等真实行为倾向，固定轮数（如 3 轮）硬截断。
   - 多轮硬断言：重问已给事实次数 = 0；第 2/3 轮字数不超过第 1 轮 1.2–1.3 倍；相邻两轮回复的字符 3-gram Jaccard 相似度 < 0.35（抓「换标题重发公文」）；已答硬约束在后续推荐中 0 违背。
   - 来源：https://promptfoo.dev/docs/providers/simulated-user ；https://deepeval.com/docs/metrics-knowledge-retention
6. **Holdout 留出集纪律**：改版过程中只用训练/回归集迭代；`evals/holdout.json` 在冻结后才跑一次。触发 description 修改用 60% train / 40% test 分开评估，按 test 分选词，防把测试例背下来。
   - https://github.com/anthropics/skills （skill-creator `improve_description.py`）
7. **代码断言防误伤三原则**：查模式不查符号个数（不数 `1. 2. 3.` 列表，推荐方向列表合法）；字数统一「去空白字符数」口径且分场景传阈值；数字重复需做归一化与窗口/确认豁免（不把合理对比当复述）。
