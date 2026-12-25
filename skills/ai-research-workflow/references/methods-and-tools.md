# 入门路径与资源选择

读者从已经能独立完成的动作往后走。时间只够一次练习时，优先做表中一个动作并检查产物。已拿到论文的人可从“对照原文”直接开始。

## 按任务跳转

| 当前任务 | 从哪里学，怎样算完成 |
| --- | --- |
| 第一次用 Git | 先在个人练习仓库找到变更行和提交记录。有 GitHub 账号时可再练一次分支和合并。[GitHub Skills](https://github.com/skills/introduction-to-github) |
| 看懂数据 | 用一小张表说清每行代表谁、同一对象出现几次、哪列有缺失。中文读第四章分组和第七章缺失数据，英文从第 8 课准备数据开始。[Joyful Pandas](https://github.com/datawhalechina/joyful-pandas) · [Data Science for Beginners](https://github.com/microsoft/Data-Science-For-Beginners) |
| 做第一次预测 | 先选下方字符练习。已有 Python 基础和表格数据可用 Pipeline 学习预处理与评测，手工检查一条误判。[scikit-learn MOOC](https://github.com/INRIA/scikit-learn-mooc) |
| 课程看得懂，自己写不出 | 英文课程用 clean 版 Notebook，先逐格预测输入输出，再重启内核复跑。需要理解梯度时，从一个标量运算回推。[fast.ai](https://github.com/fastai/course22/tree/master/clean) · [micrograd](https://github.com/karpathy/micrograd) |
| 确定题目 | 从一次实际失败写出对象、比较对象、约束与预期变化。用一篇近邻论文反驳自己的新颖性判断。[Learning Research](https://github.com/pengsida/learning_research) · [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) |
| 对照原文 | 先按题目和引用筛选，再对核心论文定位图号、输入、公式、评测和代码。输出一条原文到代码的对应关系。[检索与阅读](https://github.com/qiyuangong/How_to_Search_and_Read_a_Paper) · [带注释的实现](https://github.com/labmlai/annotated_deep_learning_paper_implementations) |
| 选择复现范围 | 用一张图倒查保存的结果、模型权重和训练数据。只有作者的结果文件时，可检查绘图和聚合；有权重及评测数据时，可独立算分；从初始化开始才涉及重训。[Model Soups](https://github.com/mlfoundations/model-soups) · [公开复现报告](https://rescience.github.io/read/) |
| 做受控比较 | 先列改变的因素、每组可调的参数及固定条件。预算相同时记录失败和所有候选，按预设验证规则挑选。[Tuning Playbook](https://github.com/google-research/tuning_playbook) |
| 写出结论 | 把对照、指标、样本、局限写在图旁。让同伴从报告里挑一个数，依说明找到产生它的命令。[写作指南](https://github.com/zlab-princeton-internal/writing-guide) · [研究代码发布](https://github.com/paperswithcode/releasing-research-code) |

## 字符预测练习

仅需 Python 3 标准库。下面的命令从 Skill 目录运行，其他工作目录请使用脚本的实际绝对路径。脚本只读内置的教学词表，结果输出到终端。

1. **先预测**　训练词是 `aaaa, ab, bbbb, ba`。候选字符只有 a 和 b。每个词从第二个字符开始预测，词与词之间断开。只看全局时，两个字符各出现 4 次。看前一个字符时，a 后接 a 有 3 次、接 b 有 1 次。每格加一平滑，得到 P(b|a) = 2/6。请预测重复字符占多数时哪种模型更有利。
2. **核验**　运行 `python scripts/character_baseline.py --case repeat`。在 `aaa, bbb, aab, bba` 中圈出 8 个预测位置。用自然对数计算每个真实后继的 −ln(p)，取平均，越小越好。检查脚本给出的受益和受损位置数。
3. **换例**　把评测词换为 `aba, bab, abb, baa`，训练词和算法保持相同。先判断结果方向，再运行 `python scripts/character_baseline.py --case switch`。让读者用相邻字符的重复比例解释差异。

4. **找反转点**　请读者先猜“重复一半够吗”。用 `python scripts/character_baseline.py --repeats 4` 检查，再改成 `5`。这里用八个独立字符对，目标 a、b 各四次。可选 0 到 8 的整数，也可用[双语 Notebook](https://github.com/Starry-cz/ai-research-workflow/blob/main/examples/model-ranking.ipynb)画图。

**核对依据**　全局模型始终给真实字符 1/2，条件模型对重复给 2/3，对切换给 1/3。前两组分别重复 6 次和 2 次。每把一次切换换成重复，条件模型的平均损失下降 ln(2)/8，重复 5 次时首次优于基线。这个界限取决于训练计数、平滑和指标。计数思路参考 [makemore](https://github.com/karpathy/makemore)。

**迁移到自己的课题**　让读者指出真实任务中可能改变排名的一项样本属性，例如文本长短。先定分组规则，保留同一批样本上两个模型的逐项预测，再比较各组样本量、组内差异与整体差异。看过结果才想到的分组写成探索性分析，另找数据确认。

## 研究判断与工具

- **AI 辅导**　请读者复述一项决定的理由，再换一个条件考查。例如从预测新用户换成预测老用户未来行为，追问哪个字段会泄漏。记录初判、建议、证据与修正。普通笔记即可，需项目内长期追踪时再看 [Ducktor](https://github.com/HKUSTDial/Ducktor) 或 [DeepSeek-Ducktor](https://github.com/HKUSTDial/DeepSeek-Ducktor)。
- **工具升级**　多次重建环境有冲突时考虑 uv。手工记录难以追踪多轮运行时考虑 MLflow，版本化大文件时考虑 DVC。先试一项已有任务，确认同伴能从记录找回配置和结果。
- **专项评测**　LLM 或 Agent 需任务集和评分器时考虑 Inspect 或 lm-evaluation-harness；检索与生成难以分责时考虑 RAGChecker。模型评分需用人工样例核对。

## 在完整仓库内查询

在工具库根目录按任务查知识卡，例如 `python scripts/query_knowledge_base.py --query 复现范围`。查工具用 `python scripts/query_knowledge_base.py --tools --level L1 --query 分组`。独立安装时直接使用上表。
