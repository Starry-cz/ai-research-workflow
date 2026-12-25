# AI 科研资源库

**简体中文** · [English](RESOURCES.en.md)

从手里的材料出发，选一个任务，按建议的章节做一次练习。完整项目见[核心工作流](CORE_RESEARCH_WORKFLOW.md)，选题、复现、评测和写作的具体做法见[知识库](BEGINNER_METHODS_AND_TOOLS_KB.md)。

从仓库根目录可按项目名、任务、语言说明或能力等级检索全部入口。关键词按空格拆分并同时匹配。费用、许可和依赖以实际使用时的官方说明为准。

```text
python scripts/query_knowledge_base.py --tools --query "中文 分组" --level L1
python scripts/query_knowledge_base.py --tools --query "Model Soups"
```

## 从任务找到第一份资料

| 我现在要做什么 | 先打开哪里 |
| --- | --- |
| 第一次运行代码 | 打开[仓库演练](../examples/first-workflow-drill/README.md)。遇到环境、Git 或 Python 问题时查[工具基础](#l0l1工具与计算机基础)。 |
| 跟着课做过，想独立完成 | 从[课程作业到第一份研究报告](#从课程作业到第一份研究报告)选择一个薄弱环节。用一条实际预测或一张图核对。 |
| 学会一个能解释的模型 | 从[学习资源](#l0l2机器学习与深度学习)选经典机器学习或深度学习，再用[代码示例](#按代码示例练习)核对一个预测。 |
| 选题并读第一篇论文 | 到[论文入口](#选题检索与会议)找候选，再到[阅读指南](#l1l3论文阅读与科研能力)选方法。留下题目、原文版本和一个仍待解释的结果。 |
| 复现或改进已有结果 | 从[复现与实验工程](#l2l3复现实验与研究工程)查训练、评测或调参。保存命令、配置、比较对象和失败记录。 |
| 准备组会、投稿或交接 | 用[结果审计卡](../templates/15-result-claim-audit.md)逐句核对结论，再用[投稿归档卡](../templates/09-submission-review-archive.md)锁定版本。发布材料时查[数据、代码与归档](#数据代码与归档)。 |

## 从课程作业到第一份研究报告

**有代码，离开教程就不会做。** 微软课程用课前题、练习和课后题检查理解。fast.ai 提供保留代码、去掉讲解和输出的 clean 版本。结合两种设计，先写出某个单元格的预期，再运行，最后只改输入中一个条件，解释为什么结果变化。把判断失误的那一处记进学习笔记。[微软数据科学课程](https://github.com/microsoft/Data-Science-For-Beginners) · [fast.ai clean](https://github.com/fastai/course22/tree/master/clean) · [Zero to Hero](https://github.com/karpathy/nn-zero-to-hero)

**有论文，想知道复现到哪算完成。** Model Soups 作者已保存部分结果，可以从结果文件直接生成图。比较两份公开复现报告，找出各自复用的输入与实际重新执行的步骤。组会展示时，用“从作者的结果重绘图”“用公开权重重新评测”或“重新训练并评测”准确描述自己的工作。[论文代码](https://github.com/mlfoundations/model-soups) · [复现报告](https://rescience.github.io/read/)

**有分数，准备第一次组会。** 用一页说明问题、对照、实际结果和仍待解释的差异。请同伴指出图里比较的是谁、误差线代表什么、哪句话需要额外证据。再回到实验记录修订图注和结论。[写作与讨论](https://github.com/zlab-princeton-internal/writing-guide) · [图表排版](https://github.com/cmu-ci-lab/writing)

| 资料 | 推荐章节、练习与前置条件 |
| --- | --- |
| [Data Science for Beginners](https://github.com/microsoft/Data-Science-For-Beginners) | 第 8 课讨论如何处理缺失、错误和不完整数据。取十行样本，记下清洗前后行数和每条删除规则。<br>**进入成本**：英文课程可在线读，实操需数据表和相应的 Python 环境。先确认缺失原因，保留原始数据。 |
| [Joyful Pandas](https://github.com/datawhalechina/joyful-pandas) | 第四章练分组，第七章练缺失数据，第十章看时间序列。按用户分组，对比总行数、用户数和跨集合重复用户数。<br>**进入成本**：中文习题，可用自己的小表在本地 Python 和 pandas 上练习。划分单位由预测对象决定。 |
| [fast.ai course22](https://github.com/fastai/course22) | clean 目录提供去掉讲解与输出的课程 Notebook。先预测单元格结果，重启内核后从头运行，记录第一个偏差。<br>**进入成本**：英文材料，需基础 Python，Notebook 的模型训练开销因课而异。按具体课程版本核对依赖与数据。 |
| [ML Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) | 第 4 模块覆盖混淆矩阵、分类指标、类别不平衡和交叉验证。用同一批验证预测比较两个阈值的漏报与误报。<br>**进入成本**：英文课程，需基础编程和分类模型输出，指标练习用 CPU 即可。选阈值用验证集，最终效果留给独立样本。 |
| [scikit-learn CV](https://scikit-learn.org/stable/modules/cross_validation.html) | 按任务对照分组与时间顺序划分。列出每折训练与评价对象的交集，或训练结束和预测开始时间。<br>**进入成本**：英文文档可在线阅读，运行划分示例需 Python 和 scikit-learn。组隔离与未来预测可能要同时满足。 |
| [Research4CSBeginners](https://github.com/SecureNexusLab/Research4CSBeginners) | 第 3 章从论文定位代码、数据、环境和运行命令。给一行论文结果标出仓库版本、命令、数据和缺失项。<br>**进入成本**：中文手册，预检只需浏览器，实际复跑依赖原项目的数据和算力。具体参数以原论文与对应代码版本为准。 |
| [Model Soups](https://github.com/mlfoundations/model-soups) | Code 节拆开模型下载、独立评测、权重组合与绘图。追踪一张图用到的 JSONL，列出自行运行和复用的步骤。<br>**进入成本**：英文说明。阅读现成数据可只用浏览器，模型评测还需权重、数据与算力。上游重跑步骤会重建相应文件，操作前使用独立副本。 |
| [ReScience C](https://rescience.github.io/read/) | 可按原题找到复现报告，部分条目同时给出代码和公开评审。摘出一条原主张、一处复现偏差及报告给出的解释。<br>**进入成本**：英文论文目录，阅读报告通常只需浏览器，逐项复跑成本另计。以对应报告实际重做的步骤为准。 |
| [ZLab Writing Guide](https://github.com/zlab-princeton-internal/writing-guide) | 对照文章结构与结论部分，检查如何解释发现的意义。将一句泛化表述改写为带数据、对照、局限的结论。<br>**进入成本**：英文实验室指南，准备一段自己的摘要或结论即可练习。排版和篇幅以目标会议当期要求为准。 |
| [CIRL Writing](https://github.com/cmu-ci-lab/writing) | Figures and tables 节讨论图注、字体、栏宽与版面。按最终栏宽检查一张图，补上统计单位、图例与读图结论。<br>**进入成本**：英文材料，审读可使用现有图稿，复用排版代码需准备相应 LaTeX 环境。指南偏视觉和图形学，示例尺寸依赖模板。 |

## 从热门项目借鉴哪些具体做法

**先让一个预测可以手算。** makemore 的 bigram 示例只需要理解当前字符和下一字符的关系。micrograd 的标量计算图则适合追踪一次 `backward()`。如果卡在“概率怎么算”，看前者并手填一行计数；如果卡在“权重为什么往这个方向更新”，看后者并手算一个导数。两项都能在增加模型复杂度前发现实现错误。[makemore](https://github.com/karpathy/makemore) · [micrograd](https://github.com/karpathy/micrograd)

**从 Notebook 走到可复跑的实验。** scikit-learn 的常见错误章节用特征选择演示了数据泄漏。先划分，再把预处理放进每折训练的 Pipeline。等这段流程稳定后，参考 Made With ML 把同一工作负载从 Notebook 移到脚本。让两种入口读取同一划分，对齐预测条数及指标后再引入实验追踪。[scikit-learn 示例](https://scikit-learn.org/stable/common_pitfalls.html) · [Made With ML](https://github.com/GokuMohandas/Made-With-ML)

**公平比较有时要求分别调参。** Tuning Playbook 区分研究变量、需要调优的干扰参数和固定参数。例如研究网络深度时，两个深度各自适用的学习率可能不同。先写清深度的候选值、两边可用的学习率搜索范围和预算，再锁定验证集选择规则。预算只够采用一个学习率时，在报告里写清这个限定条件。[Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook)

**从展示图追到产生数字的命令。** Scientific Visualization 适合对照图和绘图代码选择刻度、单位与版面。Releasing Research Code 列出了依赖、训练、评测、预训练模型和结果表等发布材料。合起来的一次交接练习是让同伴选中报告中的一个点，从图注找到结果文件，再运行评测命令核对它。[Scientific Visualization](https://github.com/rougier/scientific-visualization-book) · [Releasing Research Code](https://github.com/paperswithcode/releasing-research-code)

## L0–L1：工具与计算机基础

| 资源与适用阶段 | 建议吸收的内容与使用边界 |
| --- | --- |
| [Introduction to GitHub](https://github.com/skills/introduction-to-github)<br>L0 | **进入成本**：英文交互练习；需 GitHub 账号和浏览器，不要求先安装 Git，模板仓库会使用 GitHub Actions。<br>**吸收与边界**：完成 branch、commit、Pull Request 和 merge 的真实闭环；本地 Git、终端和团队权限仍需单独练习。 |
| [Missing Semester](https://github.com/missing-semester/missing-semester)<br>L0–L1 | **进入成本**：中英文材料；练习需 Shell，Git 章节需本地 Git，不要求 GPU。<br>**吸收与边界**：补 Shell、Git、调试和数据整理能力；把练习嵌入实际项目，不要求先完成全部课程。 |
| [uv](https://github.com/astral-sh/uv)<br>L0–L2 | **进入成本**：英文文档；需安装跨平台可执行文件，安装器可能修改 PATH。<br>**吸收与边界**：统一 Python、环境、依赖和锁定；已有稳定项目不要只为换工具迁移，锁文件也不能固定数据、GPU 或外部 API。 |
| [JupyterLab](https://github.com/jupyterlab/jupyterlab)<br>L0–L2 | **进入成本**：英文文档；需 Python 环境和 JupyterLab，本地探索不要求 GPU。<br>**吸收与边界**：用于交互探索、教学与解释；交付前必须重启内核并从头运行，稳定逻辑逐步下沉到脚本或模块。 |
| [CS 自学指南](https://github.com/PKUFlyingPig/cs-self-learning)<br>L0–L2 | **进入成本**：中文导航可直接读；外部课程的语言、账号、环境和作业要求各异。<br>**吸收与边界**：用于筛选课程和先修关系；一次只推进与当前阻塞相关的一门课。 |
| [OSSU Computer Science](https://github.com/ossu/computer-science)<br>L0–L1 | **进入成本**：英文长期课程地图；具体课程要求分别核对。<br>**吸收与边界**：参考完整 CS 能力地图、先修关系和项目式学习；不是开始科研前的必修清单。 |

## L0–L2：机器学习与深度学习

| 资源与适用阶段 | 建议吸收的内容与使用边界 |
| --- | --- |
| [scikit-learn MOOC](https://github.com/INRIA/scikit-learn-mooc)<br>L0–L1 | **进入成本**：英文课程与 Notebook；静态内容可在线阅读，练习需基础 Python 或在线 Notebook 环境。<br>**吸收与边界**：从表格数据、预处理 Pipeline、交叉验证和评价建立第一个经典 ML baseline；课程作业不等于论文复现。 |
| [ML for Beginners](https://github.com/microsoft/ML-For-Beginners)<br>L0–L1 | **进入成本**：含简体中文等多语言材料；练习需 Python 与 Notebook。<br>**吸收与边界**：用经典任务建立基础；至少运行并修改一个作业，不只读课程文字。 |
| [动手学深度学习](https://github.com/d2l-ai/d2l-zh)<br>L1–L2 | **进入成本**：中文教材；练习需 Python 与所选框架，基础章节可先用 CPU。<br>**吸收与边界**：先掌握数据、训练循环和评价，再进入复杂模型。 |
| [PyTorch Deep Learning](https://github.com/mrdbourke/pytorch-deep-learning)<br>L1–L2 | **进入成本**：英文课程；需基本 Python，可使用本地环境或 Colab。<br>**吸收与边界**：学习张量、数据管线和训练流程；不能用高层 API 代替 shape 与梯度解释。 |
| [Neural Networks: Zero to Hero](https://github.com/karpathy/nn-zero-to-hero)<br>L1–L2 | **进入成本**：英文视频与 Notebook；需基本 Python、少量微积分，部分练习可用 Colab。<br>**吸收与边界**：练习反向传播、训练诊断和小模型实现；不能只观看视频。 |
| [Pumpkin Book](https://github.com/datawhalechina/pumpkin-book)<br>L0–L1 | **进入成本**：中文推导；需结合《机器学习》对应章节，代码核对只需基础 Python。<br>**吸收与边界**：围绕当前任务查公式，并用数值和代码核对。 |
| [Mathematics for Machine Learning](https://github.com/mml-book/mml-book.github.io)<br>L0–L2 | **进入成本**：英文教材；做练习需基础代数与微积分。<br>**吸收与边界**：按需补数学，验收是能返回当前模型或公式，不是读完全书。 |

## L1–L3：论文阅读与科研能力

| 资源与适用阶段 | 建议吸收的内容与使用边界 |
| --- | --- |
| [The Turing Way](https://github.com/the-turing-way/the-turing-way)<br>L0–L3 | **进入成本**：开放在线手册并提供多语言入口；按章阅读通常无需安装，实践章节分别涉及 Git、环境、数据或协作工具。<br>**吸收与边界**：按当前缺口学习可复现研究、项目设计、沟通、协作和伦理；开放共享仍需服从权限、同意和机构政策。 |
| [Learning Research](https://github.com/pengsida/learning_research)<br>L1–L3 | **进入成本**：中文经验可直接读；执行课程或代码需按方向另备环境、数据和算力。<br>**吸收与边界**：吸收“广度—深度—独立研究”、记录和展示思路；3D Vision 与实验室路线需自行适配。 |
| [Papers We Love](https://github.com/papers-we-love/papers-we-love)<br>L1–L3 | **进入成本**：英文目录；论文语言、开放获取和知识前置随条目变化。<br>**吸收与边界**：选读并讨论与当前问题相关的论文，不把集合当成必读书单。 |
| [How to Search and Read a Paper](https://github.com/qiyuangong/How_to_Search_and_Read_a_Paper)<br>L1–L3 | **进入成本**：中文指南；真实检索可能受机构订阅、登录和数据库变化影响。<br>**吸收与边界**：学习分层检索与阅读，只精读核心论文；重要表述回到原文。 |
| [Annotated Deep Learning](https://github.com/labmlai/annotated_deep_learning_paper_implementations)<br>L2–L3 | **进入成本**：英文解释与 PyTorch 代码；需能读公式、张量和训练代码。<br>**吸收与边界**：建立论文—公式—实现映射；教学实现不等于论文官方复现。 |

## L2–L3：复现、实验与研究工程

| 资源与适用阶段 | 建议吸收的内容与使用边界 |
| --- | --- |
| [Tuning Playbook](https://github.com/google-research/tuning_playbook)<br>L2–L3 | **进入成本**：英文方法手册；需已有稳定 baseline、训练管线、指标和预算。<br>**吸收与边界**：学习变量、实验轮次和诊断；baseline 未跑通前不做大规模调参。 |
| [MLflow](https://github.com/mlflow/mlflow)<br>L2–L3 | **进入成本**：英文文档；本地记录需 Python，多人服务另需存储、权限与运维。<br>**吸收与边界**：在 run 数量难以手工比较后记录参数、指标、代码版本和 artifact；追踪平台不自动保证公平实验、科学解释或备份。 |
| [Releasing Research Code](https://github.com/paperswithcode/releasing-research-code)<br>L2–L3 | **进入成本**：英文指南；需已有代码和结果，能够核对依赖、许可证、权重与命令。<br>**吸收与边界**：检查发布完整性；README 外观不能代替真实复现。 |
| [Made With ML](https://github.com/GokuMohandas/Made-With-ML)<br>L1–L3 | **进入成本**：英文课程；需基本 Python 与 ML 概念，官方提供个人电脑路径。<br>**吸收与边界**：从可运行工作负载渐进到脚本、测试和追踪；集群与生产化不是首次闭环前置。 |
| [Cookiecutter Data Science](https://github.com/drivendataorg/cookiecutter-data-science)<br>L2–L3 | **进入成本**：英文文档；生成项目需本地 Python 与命令行。<br>**吸收与边界**：参考数据、代码、模型与报告分离；没有重复运行或协作需求时保持最小目录。 |
| [Lightning Hydra Template](https://github.com/ashleve/lightning-hydra-template)<br>L2–L3 | **进入成本**：英文文档；需熟悉 Python、PyTorch、配置和命令行。<br>**吸收与边界**：参考配置化实验和日志；先能解释普通训练循环，再迁移复杂框架。 |

## 科研流程与 AI 辅助

| 资源与适用阶段 | 建议吸收的内容与使用边界 |
| --- | --- |
| [Academic Research Skills](https://github.com/Imbad0202/academic-research-skills)<br>L1–L3 | **进入成本**：中英文说明；实际调用需受支持的 AI 编程客户端与模型访问，部分导出另需本地工具。<br>**吸收与边界**：按当前阶段参考一项调研、写作或审查技能；不一次加载全部流程。 |
| [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)<br>L1–L3 | **进入成本**：中文 handbook 可直接读；调用 skills 需受支持的 AI 客户端和自己的研究材料。<br>**吸收与边界**：参考问题澄清、计划和反馈结构；不能替代真实导师与领域判断。 |
| [AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw)<br>L2–L3 | **进入成本**：多语言说明；完整运行需 Python、OpenClaw、模型访问与任务执行环境。<br>**吸收与边界**：借鉴阶段产物、检查点和归档；自动生成的研究内容不能视为已经验证。 |
| [CCF-Figure](https://github.com/Deepshare-Official/CCF-Figure)<br>L2–L3 | **进入成本**：中英文模板；skill 需 Claude Code 或 Codex，出图还需图像模型或绘图工具。<br>**吸收与边界**：参考示意图结构；必须核对变量、关系和来源并保留可编辑源文件。 |

## L2–L3：LLM、Agent 与 RAG 评测

| 资源与适用阶段 | 建议吸收的内容与使用边界 |
| --- | --- |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai)<br>L2–L3 | **进入成本**：英文文档；需 Python、模型/API 凭据和任务所需环境，部分评测涉及费用与安全边界。<br>**吸收与边界**：用 dataset、solver、scorer 和日志组织 LLM/Agent 评测；预置 eval 和框架本身不能证明模型安全。 |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)<br>L2–L3 | **进入成本**：英文文档；不同后端需额外安装 Torch、GPU 推理栈或 API 依赖。<br>**吸收与边界**：共享标准或自定义 YAML 任务，并固定 commit、模型参数和解析；公共 benchmark 不代表真实任务，不同后端结果需核验。 |
| [RAGChecker](https://github.com/amazon-science/RAGChecker)<br>L2–L3 | **进入成本**：中英文教程；需 Python、RAG 结果和支持的模型/凭据，先建立可解释检索 baseline。<br>**吸收与边界**：分别诊断检索器和生成器；自动 claim-level 指标必须用人工小集校准，不能只报综合分数。 |

## 按代码示例练习

| 项目 | 阅读位置与练习产物 |
| --- | --- |
| [makemore](https://github.com/karpathy/makemore) | 从字符计数建立 bigram，再读同一预测任务的其他实现。 把一行计数转成下一字符的条件概率，手算一个留出样本的损失。<br>**进入成本**：英文 README；计数练习可用纸笔，运行上游训练脚本需要 Python 与 PyTorch。 完整模型的训练时间与计数示例不同。 |
| [micrograd](https://github.com/karpathy/micrograd) | 沿标量计算图检查每个运算的局部梯度。 在 README 示例中改一个输入，先手算再与 backward 的结果比对。<br>**进入成本**：英文示例；需要基础 Python 与导数知识，可在 CPU 做标量练习。 标量算例只覆盖对应运算，张量形状和广播另行检查。 |
| [Python Data Science Handbook](https://github.com/jakevdp/PythonDataScienceHandbook) | 按 NumPy、pandas、可视化和机器学习主题阅读可执行 Notebook。 选一个表格操作，在自己的小表上核对行数、缺失值和统计单位。<br>**进入成本**：英文书稿可在线阅读，运行对应 Notebook 需要 Python 与章节使用的库。 复用 Notebook 时核对教材版本与本地依赖。 |
| [Scientific Visualization](https://github.com/rougier/scientific-visualization-book) | 结合图例与绘图代码学习刻度、布局与视觉编码。 从自己的结果文件重画一张图，标出单位、样本数与误差线含义。<br>**进入成本**：英文图册可在线阅读，复跑示例需要 Python、Matplotlib 和对应素材。 图的视觉样式无法决定采用哪种统计量。 |
| [fastbook](https://github.com/fastai/fastbook) | 用 Notebook 将数据、学习器、预测与错误分析串起来。 选一个分类例子，手工核对两个误判样本和标签。<br>**进入成本**：英文 Notebook 可在线阅读，运行示例需相应版本的 fastai 和数据。 训练成本因章节、数据与模型而异。 |

## 按任务查其余资源

完整机器目录见 [tools.yml](../tools.yml)。上方各表按学习成本展开精选项目，下方列出其余入口及各自适合交付的产物。

### 选题、检索与会议

| 入口 | 用完留下什么 |
| --- | --- |
| [CosmosPaper](https://github.com/ulairii/cosmospaper) | 建立带原文链接、筛选理由和待核验项的小型候选论文集合。 |
| [Cool Papers](https://papers.cool/) | 形成按任务筛选并回到原文核验的会议或 arXiv 论文清单。 |
| [CCFDDL](https://ccfddl.com/) | 建立含官方 CFP、时区、截止时间和最后核验日期的投稿规则卡。 |
| [CV Paper Portal](https://github.com/hongsong-wang/CV_Paper_Portal) | 形成与当前视觉任务相关且已回到正式论文版本的候选表。 |
| [AI arXiv Paper Portal](https://github.com/hongsong-wang/AI_arXiv_Portal) | 形成带主题、版本日期、原文与代码状态的近期论文跟踪表。 |
| [Paper Copilot](https://papercopilot.com/) | 建立经会议官网或 OpenReview 交叉核验的论文与评审信息记录。 |
| [AI Conferences Info](https://github.com/george-gca/ai_conferences_info) | 形成按会议、年份和任务筛选，并回到原始页面核验的论文表。 |
| [Best Papers of Top Venues](https://github.com/SarahRastegar/Best-Papers-Top-Venues) | 选择与当前问题相关的获奖论文，完成阅读卡并说明为何可借鉴。 |
| [arXiv](https://arxiv.org/) | 保存 arXiv ID、版本日期、PDF 和正式发表版本之间的关系。 |
| [Google Scholar](https://scholar.google.com/) | 记录完整查询式、筛选结果、引用追踪路径和原文核验状态。 |
| [DBLP](https://dblp.org/) | 建立作者、论文、会议和正式书目版本的可核验主记录。 |
| [OpenReview](https://openreview.net/) | 保存论文版本、公开评审、作者回复和最终决定的来源链接。 |
| [Hugging Face Trending Papers](https://huggingface.co/papers/trending) | 形成带原文、日期、入选理由和待核验代码状态的近期候选论文表。 |
| [OpenAlex](https://openalex.org/) | 保存查询条件、OpenAlex/DOI 等稳定标识、候选关系和回到原文或正式书目的核验记录。 |
| [Zotero](https://www.zotero.org/) | 建立论文主记录、查询来源标签、阅读状态和版本链，使用合并而非直接删除的方式处理重复项。 |

### 数据、代码与归档

| 入口 | 用完留下什么 |
| --- | --- |
| [GitHub](https://github.com/) | 锁定作者仓库、commit、release、许可证和可重新运行的命令。 |
| [Git LFS](https://git-lfs.com/) | 为确有版本需求的大文件建立跟踪规则，并记录远端、许可证和下载验证方式。 |
| [DVC](https://github.com/treeverse/dvc) | 在数据或模型版本开始混乱时，让一次实验能够恢复到对应代码、配置与数据状态。 |
| [Hugging Face Datasets](https://huggingface.co/datasets) | 建立数据卡，记录来源、许可证、revision、schema、划分与风险。 |
| [Kaggle Datasets](https://www.kaggle.com/datasets) | 完成数据来源和许可证核验，并留下一个可运行的原型与数据卡。 |
| [Zenodo](https://zenodo.org/) | 形成冻结 release、核验后的元数据、版本 DOI、许可证与引用说明。 |

### AI 导师与开发辅助

| 入口 | 用完留下什么 |
| --- | --- |
| [Ducktor](https://github.com/HKUSTDial/Ducktor) | 一条包含研究者初始判断、AI 建议和证据出处的复盘记录。 |
| [DeepSeek-Ducktor](https://github.com/HKUSTDial/DeepSeek-Ducktor) | 从一张经验卡追到原始来源，再给自己的实验补一条适用条件。 |
| [GitHub Copilot](https://github.com/features/copilot) | 保存 AI 建议、实际代码 diff、测试结果和未采纳理由。 |
| [Google AI Studio](https://aistudio.google.com/) | 保存模型版本、提示词、参数、输入样本、输出和人工核验结果。 |

### 语言模型与专项学习

| 入口 | 用完留下什么 |
| --- | --- |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | 完成一课对应的可运行示例，并记录模型、数据、成本和安全边界。 |
| [LLMs from Scratch](https://github.com/rasbt/LLMs-from-scratch) | 实现并解释一个从 tokenizer、注意力到训练或微调的最小模块。 |
| [LLM Course](https://github.com/mlabonne/llm-course) | 按当前目标完成一条路线中的实验，并留下配置、日志与评估。 |
| [Prompt Engineering Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | 建立版本化 prompt、测试集、指标和失败案例，而不是只保存技巧列表。 |
| [OpenAI Cookbook](https://github.com/openai/openai-cookbook) | 运行一个与当前任务对应的最小示例，并改写为可测试、可替换模块。 |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | 实现一个工具边界明确的 Agent 小任务，并记录轨迹、成本、失败和安全检查。 |
| [nanochat](https://github.com/karpathy/nanochat) | 完成一次小规模训练或评估实验，保存数据、配置、日志、资源和结果。 |
| [Datawhale LLM Cookbook](https://github.com/datawhalechina/llm-cookbook) | 完成一个中文 LLM 实践，并记录来源、配置、评估和适用边界。 |
| [OpenAI Evals](https://github.com/openai/evals) | 建立任务特定的测试集、评分规则、基线、运行配置和误差分类。 |

## 如何吸收一个外部项目

不要复制整个仓库的目录或 README。先填写下面六项：

```text
当前阻塞：它解决我的哪个具体问题？
适用阶段：L0 / L1 / L2 / L3？
最小入口：先运行哪一课、哪条命令或哪份模板？
进入成本：主要语言、前置能力、账号、依赖、算力和可能费用是什么？
验收产物：代码、阅读卡、配置、日志还是报告？
重要边界：领域、维护、许可证、费用或自动化风险是什么？
停止条件：什么情况下不再继续投入？
```

如果不能回答“下一项可验收产物是什么”，先不要把它加入主学习路线。

## 发现更多资源

[Awesome Machine Learning Resources](https://github.com/ZhiningLiu1998/awesome-machine-learning-resources)可用于发现方向型资源，并为长期不活跃的条目标记状态。此类聚合目录只负责发现候选；是否采用仍要回到原项目核对维护状态、许可证、前置能力和最小产物。
