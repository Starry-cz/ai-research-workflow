# 零基础 AI 科研方法与工具知识库

按问题查方法，按项目名查工具。想动手时可从[字符预测实验](CORE_RESEARCH_WORKFLOW.md#跟着一个小课题走完全程)开始。原有条目的核对日期为 2026-08-12，新卡在 JSON 中标注各自的核对日期。

机器可读条目保存在 [`knowledge-base.json`](../knowledge-base.json)，终端查询脚本为 [`query_knowledge_base.py`](../scripts/query_knowledge_base.py)。例如：

```powershell
python scripts/query_knowledge_base.py --query 文献
python scripts/query_knowledge_base.py --level L0 --activation 立即
python scripts/query_knowledge_base.py --activation 专项研究
python scripts/query_knowledge_base.py --query "复现范围"
python scripts/query_knowledge_base.py --tools --query "中文 分组" --level L1
```

## 三层启用规则

| 启用时机 | 判断方式 |
| --- | --- |
| **立即** | 当前动作本身就需要，且能在一次练习中留下可验证产物。 |
| **规模增长后** | 手工方式已经出现重复、混乱或交接成本，再引入追踪、版本或归档系统。 |
| **专项研究** | 只有明确开展 LLM、Agent 或 RAG 评测时启用，不进入通用零基础前置。 |

## 从第一次选题到组会

### `first-research-question` · 选题只有一个方向，怎样缩小成第一个问题？

把“我想做推荐系统”缩小到“预测新用户的首次选择时，候选模型能否在同一批用户上超过热门榜的命中率？”先确认是否有新用户可用的输入，再写下失败时准备检查什么。

**自查**　同伴能用这句话说明两组分别做什么，什么结果会否定预期。[操作指南](DIRECTION_FIRST_CHOICE.md) · [项目示例](https://github.com/pengsida/learning_research)

### `first-independent-comparison` · 只有 CPU，怎样脱离教程独立做一次对照实验？

对着代码能跟上时，先关掉输出，用自己的话预测下一步。跑完第一组词后，把评测词换一组，看看训练中有用的规律到哪里会失效。

**自查**　手算其中一个字符的负对数概率，再解释两组模型排序为何相反。[操作指南](CORE_RESEARCH_WORKFLOW.md) · [项目示例](https://github.com/karpathy/makemore)

### `split-by-deployment` · 同一用户有多行时，如何划分数据避免泄漏？

一张表里有 20 人、每人 5 条记录。对新用户任务，检查重叠用户数；对下一次行为任务，检查时间边界。即使随机种子相同，这两个问题也需要各自的划分。

**自查**　预测新用户时检查身份交集为空。预测未来时抽查样本，确认训练可见时间早于预测时点。[操作指南](DATASET_FIRST_AUDIT.md) · [项目示例](https://github.com/datawhalechina/joyful-pandas)

### `reproduction-scope` · 重画了一张论文图，怎么说明复现范围？

先圈出作者提供的结果文件，再从绘图函数往前找。若只读取作者预先算好的数，汇报就写“根据作者公开结果重绘”。若还运行了模型，补上权重、数据和评分脚本。

**自查**　换一位同伴根据记录说出哪些数字由你算出，哪些来自已有文件。[操作指南](BASELINE_STABILIZATION_GATE.md) · [项目示例](https://github.com/mlfoundations/model-soups)

### `fair-model-selection` · 候选方法调参多次，怎样公平比较默认基线？

假设候选选了十组里最好的一次，基线只跑默认参数。先报告这两个配置的观察，再给基线安排可比的验证机会。若预算不足，明确当前比较范围。

**自查**　检查两边是否都有可比的选择机会，并能从全部尝试重建最终选择。[操作指南](FAIR_TUNING_BUDGET.md) · [项目示例](https://github.com/google-research/tuning_playbook)

### `first-research-report` · 组会只有一张结果图，第一份研究报告怎么写？

用一句话写清比较对象和条件，报告图中最关键的差异和一个例外。最后提出下一项具体检查，例如改用按用户划分后，差异是否仍在。

**自查**　请同伴从图中选一个数，找到原始运行和重算方式。读者应能指出结论的适用条件。[操作指南](RESULT_TO_CLAIM.md) · [项目示例](https://github.com/zlab-princeton-internal/writing-guide)

## 用一次独立作答检查自己学会了什么

下面三项练习按当前卡点任选一项，可用纸笔完成。资料入口核对日期为 2026-12-10。

### `mentor-decision-replay` · 把 AI 建议变成自己的决定

**练习题**　要预测下一位新用户的行为，同一个人的五次访问应该分到同一侧，还是随机分到训练和测试两侧？先写下你的选择和理由，再让 AI 提一个可能改变答案的问题。

**核对**　查看数据里的用户标识，统计划分两侧共有多少用户。若目标是评估新用户，交集应为空。把原判断、AI 建议、最终由谁决定以及划分脚本或统计结果记在同一条实验记录里。[scikit-learn MOOC](https://github.com/INRIA/scikit-learn-mooc)

**换题**　明天合上记录，考虑“预测老用户下一次访问”。解释此时为什么要检查时间顺序，并给出一个训练阶段看见未来信息的反例。能够独立解释后再给上一条记录补一行答案。

| 使用场景 | 可借鉴的功能 |
| --- | --- |
| 构思阶段需要质询 | 读 idea 评估手册，选一条质疑回到论文或数据核对。[Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) |
| 多次讨论后记不清谁做了决定 | Ducktor 用项目内的 `.duck/notebook.md` 保存原则，用 `.duck/decisions.md` 记录决策归属。手工练习只需在现有实验记录加一段。[Ducktor](https://github.com/HKUSTDial/Ducktor) |
| 已在用 DeepSeek Harness | DeepSeek-Ducktor 在该宿主中提供命令和经验卡页签，安装前按上游说明核对宿主版本。[DeepSeek-Ducktor](https://github.com/HKUSTDial/DeepSeek-Ducktor) |

### `paper-figure-recall` · 合上论文，讲清一张图

从读书会挑一篇与你的任务有关的论文。读图后合上原文，写下横轴、纵轴、比较对象和结论。然后标出图号与实验设置，圈出自己漏写的限定条件。例如两条曲线在相同训练步数下分数不同，若单步耗时未知，“更省时间”仍需计时数据。换一幅图重做，把第一次漏掉的条件作为自查题。[Papers We Love](https://github.com/papers-we-love/papers-we-love) · [Learning Research](https://github.com/pengsida/learning_research)

### `gradient-by-hand` · 一个不用 GPU 的反向传播练习

设损失为 `L(w) = (2w − 3)²`。在 `w = 1` 先预测梯度符号及一步梯度下降会往哪个方向走。展开或用链式法则得到 `4(2w − 3)`，此处为 −4。用普通计算器取 `h = 0.001`，计算 `[L(w+h) − L(w−h)] / (2h)`。换成 `w = 2`，先预测，再核对。想看代码时只读标量反向传播部分。[micrograd](https://github.com/karpathy/micrograd) · [南瓜书](https://github.com/datawhalechina/pumpkin-book) · [动手学深度学习](https://github.com/d2l-ai/d2l-zh)

### 遇到其他卡点时，从一份资料开始

| 当前卡点 | 先完成的动作 |
| --- | --- |
| 找不到输入文件 | 用终端定位当前目录和文件，写出从项目根目录出发的相对路径。Unix shell 练习适合 Bash 环境。[Software Carpentry Shell](https://github.com/swcarpentry/shell-novice) |
| 同一脚本昨天还能跑 | 在练习仓库中读一次 diff，指出哪一行改变了输入，记下两个提交号。[Software Carpentry Git](https://github.com/swcarpentry/git-novice) |
| 第一次做分类 | 选一节分类练习，用一句话解释标签含义，记录最常见类别作为基线的得分。[ML for Beginners](https://github.com/microsoft/ML-For-Beginners) |
| 看懂公式却找不到实现 | 选一个算子，给出输入、输出形状及对应代码行。[Annotated Implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations) · [PyTorch Tutorials](https://github.com/pytorch/tutorials) |
| 改了参数却解释不了差异 | 为下一次试验写下唯一改动、预计变化的指标和足以推翻预测的观察。[Tuning Playbook](https://github.com/google-research/tuning_playbook) |
| 同伴无法复核结果 | 请同伴从项目说明中找出数据版本、运行命令和结果位置，记下第一个找不到的环节。[The Turing Way](https://github.com/the-turing-way/the-turing-way) |

## 立即可用

### `first-github-loop`：第一次 GitHub 协作闭环

| 要点 | 内容 |
| --- | --- |
| **方法** | 在练习仓库完成分支、提交、Pull Request 和合并，再补本地 Git；不要把网页操作与本地环境混成一步。 |
| **留下** | 一个能从历史检查 branch、commit、PR 和 merge 的练习仓库。 |
| **工具** | [GitHub Skills: Introduction to GitHub](https://github.com/skills/introduction-to-github)；不要求本地 Git，适合第一次认识真实协作对象。 |
| **边界** | 完成练习不代表掌握远程所有权、团队权限或复杂冲突处理。 |

### `rebuildable-python-notebook`：可重建 Python 与 Notebook

| 要点 | 内容 |
| --- | --- |
| **方法** | 记录解释器、独立环境和直接依赖；重启内核后从头运行，消除隐藏状态。 |
| **留下** | 环境/锁文件、可从头执行的 Notebook 或脚本、干净运行日志。 |
| **工具** | [Jupyter](https://docs.jupyter.org/en/stable/)用于探索与解释；[uv](https://docs.astral.sh/uv/)可统一 Python、环境、依赖和锁定，但已有项目不必为了流行度立即迁移。 |
| **边界** | 环境锁定不自动固定数据、GPU、随机性与外部 API。 |

### `first-ml-baseline`：第一个机器学习 baseline

| 要点 | 内容 |
| --- | --- |
| **方法** | 从小型表格数据理解样本、特征、标签、划分和预处理 Pipeline，再评价简单 baseline。 |
| **留下** | 数据审查、训练—验证—测试、主指标和错误样例齐全的 Notebook。 |
| **工具** | [scikit-learn MOOC](https://inria.github.io/scikit-learn-mooc/)提供数据探索、预处理、交叉验证和练习；仓库内继续使用[第一个 ML 闭环](ML_FIRST_LOOP.md)验收。 |
| **边界** | 跑通课程作业不是论文贡献或真实项目泛化证据。 |

### `literature-map-and-library`：文献地图与主记录

| 要点 | 内容 |
| --- | --- |
| **方法** | 搜索入口负责发现，OpenAlex/DBLP/DOI 负责书目与引用关系，Zotero 负责主记录、PDF、标签和引用。 |
| **留下** | 查询与纳排记录、稳定标识、版本关系、核心论文和下一轮引用追踪方向。 |
| **工具** | [OpenAlex API](https://developers.openalex.org/api-reference/introduction)适合开放元数据查询与自动化；[Zotero](https://www.zotero.org/support/quick_start_guide)适合项目文献库和引用。 |
| **边界** | 开放索引存在覆盖、作者消歧和状态误差，关键事实必须回到原文与正式书目来源。 |

### `three-pass-paper-reading`：按价值决定阅读深度

| 要点 | 内容 |
| --- | --- |
| **方法** | 第一遍判断是否值得读；第二遍掌握内容、图表和关键引用；只有核心论文进入第三遍重建假设与实现。 |
| **留下** | 带阅读层级、主张、证据位置、假设、疑问和继续/停止决定的阅读卡。 |
| **依据** | S. Keshav 的 [How to Read a Paper](https://web.stanford.edu/class/ee384m/Handouts/HowtoReadPaper.pdf)明确区分三遍的目标。 |
| **边界** | 三遍法用于控制投入，不要求每篇论文都读到底。 |

### `reproducible-project-design`：从项目开始保留复现证据

| 要点 | 内容 |
| --- | --- |
| **方法** | 研究问题确定时同步规划数据、分析、环境、版本、协作、伦理与发布边界。 |
| **留下** | Research Brief、数据与环境身份、运行入口、评价协议、权限边界和复跑记录。 |
| **工具** | [The Turing Way](https://book.the-turing-way.org/)覆盖可复现研究、项目设计、协作、沟通和伦理；按当前缺口读一章即可。 |
| **边界** | 可复现不等于所有材料都公开；受限研究仍需元数据、协议和获授权复查。 |

### `tool-adoption-gate`：新工具准入

| 要点 | 内容 |
| --- | --- |
| **方法** | 先写当前阻塞、已有替代、最小试用、退出成本和验收产物，再决定采用。 |
| **留下** | 一张工具候选比较和采用/拒绝决定。 |
| **验证** | 工具确实解决原问题，核心证据可导出，移除工具后不丢失研究身份。 |
| **边界** | Star、榜单和宣传案例只负责发现，不承担质量证明。 |

## 规模增长后启用

### `experiment-tracking-upgrade`：实验追踪升级

| 要点 | 内容 |
| --- | --- |
| **触发** | run 数量已难以手工比较，或第二位成员需要按参数、指标和版本检索。 |
| **方法** | 先固定 `commit—config—data revision—run_id—result`，再使用 [MLflow Tracking](https://mlflow.org/docs/latest/ml/tracking/)搜索 run，必要时用 DVC 管理数据身份。 |
| **留下** | 从图表可反查 run，从 run 可反查代码、配置、数据、日志和 artifact。 |
| **边界** | 追踪平台不能自动保证公平实验、科学解释或长期备份。 |

### `research-release-and-citation`：发布、归档与引用

| 要点 | 内容 |
| --- | --- |
| **触发** | 代码和结果准备公开、投稿补充材料或冻结正式版本。 |
| **方法** | 先完成复跑和权利检查，再由作者决定许可证；使用 `CITATION.cff` 和 [Zenodo–GitHub 集成](https://help.zenodo.org/docs/github/)归档 release。 |
| **留下** | 可复跑 release、版本号、许可证决定、引用元数据、归档记录与 DOI。 |
| **边界** | 本仓库目前仍未选择许可证；任何自动化都不能替作者决定授权范围。 |

## 专项研究才启用

### `llm-evaluation-protocol`：LLM 与 Agent 评测

| 要点 | 内容 |
| --- | --- |
| **方法** | 冻结任务、模型/API、prompt、解码、权限和 scorer；先抽查样例解析，再做重复评测和人工校准。 |
| **工具** | [Inspect](https://inspect.aisi.org.uk/)适合定义任务、solver、scorer 和日志；[lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)适合共享标准或自定义任务配置。 |
| **留下** | Eval Spec、配置、原始响应/轨迹、评分、成本时延和错误分类。 |
| **边界** | 公共 benchmark 不等于真实任务，LLM judge 不得未经校准成为唯一评分者。 |

### `rag-diagnostic-evaluation`：RAG 模块级诊断

| 要点 | 内容 |
| --- | --- |
| **方法** | 分开评测解析、切分、召回、排序、上下文、生成和引用，不用一个总分掩盖失败位置。 |
| **工具** | [RAGChecker](https://github.com/amazon-science/RAGChecker)提供检索器和生成器的细粒度诊断指标；先在自己的人工小集上核验指标。 |
| **留下** | 冻结问答集、语料版本、模块级指标、失败分类和代表性样例。 |
| **边界** | 自动 claim-level 与模型评审依赖仍需人工校准，不能替代任务专家判断。 |

## 维护与核验

- 工具事实保存在 [`tools.yml`](../tools.yml)，本页只负责问题到方法与工具的路由；
- 机器知识卡中的 `tool_ids` 必须指向现有工具条目，`guide` 必须指向仓库内真实文件；
- 动态功能、费用、账号、API 和安装方式应在使用当天回到官方页面；
- 新增知识卡前先证明现有卡无法覆盖，并同时填写最小产物、验证方式和边界；
- 更新后运行 `python scripts/validate_repository.py` 和至少一条实际知识库查询。
