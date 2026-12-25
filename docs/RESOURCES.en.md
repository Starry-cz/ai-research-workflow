# AI research resources by task

[简体中文](GITHUB_RESOURCE_CATALOG.md) · [English quickstart](../README.en.md) · [Try the experiment](../examples/model-ranking.ipynb)

Choose the task that blocks your next step. Try one exercise and keep the result in your lab notes. Some resources are in Chinese. Check the source for current setup, access, costs and licensing before using services or data.

**First visit?** Try [eight predictions](../examples/model-ranking.ipynb), reproduce the numbers with the [local script](../README.en.md#run-locally), then fill out a [one-page report](../README.en.md#one-page-report). The resources below help when you need another example or a deeper explanation.

[Fundamentals](#start-with-a-small-question) · [First run](#get-a-clean-first-run) · [Models](#learn-what-a-model-computes) · [Papers](#find-a-paper-worth-reproducing) · [Reproduction](#reproduce-a-result-and-test-its-limits) · [Writing](#write-and-share-evidence) · [AI support](#use-an-assistant-while-keeping-your-own-notes) · [Extensions](#extend-an-existing-study)

## Start with a small question

| Resource | Try this |
| --- | --- |
| [Learning Research](https://github.com/pengsida/learning_research) | Sketch a path from one reading session to a reproduction and an independent follow-up. |
| [OSSU Computer Science](https://github.com/ossu/computer-science) | Pick the prerequisite that blocks your current experiment and finish one assignment. |
| [CS Self Learning](https://github.com/PKUFlyingPig/cs-self-learning) | Use the Chinese course map to find a single course with exercises you can check. |
| [ML for Beginners](https://github.com/microsoft/ML-For-Beginners) | Take a pre-lesson quiz. Predict the behavior of the starter model before running it. |
| [Data Science for Beginners](https://github.com/microsoft/Data-Science-For-Beginners) | Look at one dataset lesson. Write down who one row represents and who is absent. |
| [Mathematics for Machine Learning](https://github.com/mml-book/mml-book.github.io) | Work through one dot product by hand and match the dimensions to a model layer. |
| [Pumpkin Book](https://github.com/datawhalechina/pumpkin-book) | Use a Chinese derivation to fill in one missing algebra step, then check it numerically. |
| [The Turing Way](https://github.com/the-turing-way/the-turing-way) | Review the research design guide and write down a risk that could change your plan. |

## Get a clean first run

| Resource | Try this |
| --- | --- |
| [The Missing Semester](https://github.com/missing-semester/missing-semester) | Practise navigating between two folders and redirecting a command’s output to a log. |
| [Introduction to GitHub](https://github.com/skills/introduction-to-github) | Make a change on a practice branch. Read its diff before merging. |
| [GitHub](https://github.com/) | Record the full commit identifier and a permanent link to the exact source lines you read. |
| [uv](https://github.com/astral-sh/uv) | Create an isolated project and verify that a second environment resolves the same dependencies. |
| [JupyterLab](https://github.com/jupyterlab/jupyterlab) | Restart the kernel and run every cell in order. Record the first dependency on hidden state. |
| [Python Data Science Handbook](https://github.com/jakevdp/PythonDataScienceHandbook) | Select two columns, filter rows and verify the resulting shape by hand. |
| [Joyful Pandas](https://github.com/datawhalechina/joyful-pandas) | Work one Chinese grouping exercise. Check that grouped counts account for the original rows. |
| [scikit-learn MOOC](https://github.com/INRIA/scikit-learn-mooc) | Fit a preprocessing and prediction pipeline inside cross-validation. Keep the individual fold scores. |
| [ML Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) | Rebuild one project baseline and record its validation metric before tuning. |
| [Made With ML](https://github.com/GokuMohandas/Made-With-ML) | Turn one assumption about a feature into a data test that fails on a broken example. |

## Learn what a model computes

| Resource | Try this |
| --- | --- |
| [makemore](https://github.com/karpathy/makemore) | Count adjacent characters. Explain why smoothing changes the loss on a rare pair. |
| [micrograd](https://github.com/karpathy/micrograd) | Trace a scalar gradient and check it with a small finite difference. |
| [Zero to Hero](https://github.com/karpathy/nn-zero-to-hero) | Pause before the next operation and predict the tensor shape. Check it in code. |
| [Dive into Deep Learning (ZH)](https://github.com/d2l-ai/d2l-zh) | Run a Chinese textbook example twice. Change one hyperparameter and compare the learning curves. |
| [PyTorch Deep Learning](https://github.com/mrdbourke/pytorch-deep-learning) | Take a single batch through a training step. Record the input, output and label shapes. |
| [fast.ai course22](https://github.com/fastai/course22) | Work through a clean lesson notebook and explain one incorrect prediction. |
| [fastbook](https://github.com/fastai/fastbook) | Compare an example from the book with your own input. Note one assumption that breaks. |
| [Annotated PyTorch](https://github.com/labmlai/annotated_deep_learning_paper_implementations) | Choose a paper equation and map each term to one tensor or operation. |
| [Tuning Playbook](https://github.com/google-research/tuning_playbook) | Design a search budget for both methods. State which validation rule picks the winner. |

## Find a paper worth reproducing

| Resource | Try this |
| --- | --- |
| [Finding and reading papers](https://github.com/qiyuangong/How_to_Search_and_Read_a_Paper) | Write three search strings and record one inclusion decision for each. |
| [Papers We Love](https://github.com/papers-we-love/papers-we-love) | Choose a foundational paper and restate the problem in one sentence. |
| [Google Scholar](https://scholar.google.com/) | Follow one forward citation and check whether it directly tests the original claim. |
| [OpenAlex](https://openalex.org/) | Start with a work identifier and save a short list of related works with persistent IDs. |
| [arXiv](https://arxiv.org/) | Record the preprint version. Compare its main table with the published paper when available. |
| [DBLP](https://dblp.org/) | Verify author spelling, year and venue before creating your citation. |
| [Zotero](https://www.zotero.org/) | Store a reference with a page-specific annotation and a short note in your own words. |
| [OpenReview](https://openreview.net/) | Pair a reviewer concern with the author response and check the final paper for a change. |
| [Hugging Face Trending Papers](https://huggingface.co/papers/trending) | Use a trending item to find a paper. Check the method and benchmark in the original. |
| [CosmosPaper](https://github.com/ulairii/cosmospaper) | Search a conference topic and verify one match against its official proceedings. |
| [Cool Papers](https://papers.cool/) | Scan a summary, then locate the sentence or figure that supports it in the paper. |
| [CV Paper Portal](https://github.com/hongsong-wang/CV_Paper_Portal) | Compare two years of one venue. Save one stable baseline appearing in both. |
| [AI arXiv Paper Portal](https://github.com/hongsong-wang/AI_arXiv_Portal) | Follow a narrow topic and keep only papers with a testable connection to your question. |
| [Best Papers](https://github.com/SarahRastegar/Best-Papers-Top-Venues) | Pick an award paper and extract the strongest comparison that could falsify its claim. |
| [Paper Copilot](https://papercopilot.com/) | Inspect the coverage of a conference listing before using its aggregate statistics. |
| [AI Conferences Info](https://github.com/george-gca/ai_conferences_info) | Find the venue’s official page and identify the relevant proceedings or track. |
| [CCFDDL](https://ccfddl.com/) | Check the official call for papers for the submission stage, time zone and deadlines. |

## Reproduce a result and test its limits

| Resource | Try this |
| --- | --- |
| [Research4CSBeginners](https://github.com/SecureNexusLab/Research4CSBeginners) | Use chapter 3 to list the code, data, environment and command needed for a paper row. |
| [Model Soups](https://github.com/mlfoundations/model-soups) | Read the code instructions and separate plotting, evaluating weights and combining models. |
| [ReScience C](https://rescience.github.io/read/) | Pair a reproduction report with the source paper. Find one discrepancy and its proposed cause. |
| [Hugging Face Datasets](https://huggingface.co/datasets) | Pin a dataset revision and split. Inspect one row and check its reuse terms. |
| [Kaggle Datasets](https://www.kaggle.com/datasets) | Document the data origin, access conditions and any labels unavailable at prediction time. |
| [scikit-learn CV](https://scikit-learn.org/stable/modules/cross_validation.html) | Compare a grouped or chronological split with a random split. State which deployment each mimics. |
| [Cookiecutter Data Science](https://github.com/drivendataorg/cookiecutter-data-science) | Sketch where raw inputs, processed data and generated figures belong. |
| [Git LFS](https://git-lfs.com/) | Track a large test artifact in a practice repository. Check which file is stored as a pointer. |
| [DVC](https://github.com/treeverse/dvc) | Trace one reported number back to its data version and preprocessing stage. |
| [Lightning Hydra Template](https://github.com/ashleve/lightning-hydra-template) | Save the resolved configuration and overrides for a single debug run. |
| [MLflow](https://github.com/mlflow/mlflow) | Compare two runs with the same dataset and metric. Link the scores to their artifacts. |

## Write and share evidence

| Resource | Try this |
| --- | --- |
| [Scientific Visualization](https://github.com/rougier/scientific-visualization-book) | Redraw one comparison at its intended reading size with units and a visible baseline. |
| [CCF-Figure](https://github.com/Deepshare-Official/CCF-Figure) | Sketch the flow from input to output. Check every arrow against the implementation. |
| [ZLab Writing Guide](https://github.com/zlab-princeton-internal/writing-guide) | Rewrite a conclusion so readers can tell what changed and why it matters. |
| [CIRL Writing](https://github.com/cmu-ci-lab/writing) | Use the figures and tables guidance to test whether a caption stands on its own. |
| [Releasing Research Code](https://github.com/paperswithcode/releasing-research-code) | Ask a peer to reproduce one table row from a clean checkout using only your instructions. |
| [Zenodo](https://zenodo.org/) | Draft archive metadata with contributors, version and reuse terms. Check permissions before publishing. |

## Use an assistant while keeping your own notes

| Resource | Try this |
| --- | --- |
| [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) | Ask for a critical review of one assumption and decide what evidence would settle it. |
| [Ducktor](https://github.com/HKUSTDial/Ducktor) | Record your judgment before reading suggestions. Return later and explain why you kept or changed it. |
| [DeepSeek-Ducktor](https://github.com/HKUSTDial/DeepSeek-Ducktor) | Check client compatibility and practise on a public example. Review which project notes are saved. |
| [Academic Research Skills](https://github.com/Imbad0202/academic-research-skills) | Pick one review task and verify each suggested citation against the original source. |
| [AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw) | Trace a proposed automated workflow and mark the first decision that needs human review. |
| [GitHub Copilot](https://github.com/features/copilot) | Request one test for an existing function. Run it against a deliberately incorrect input. |
| [Google AI Studio](https://aistudio.google.com/) | Compare two prompts on the same public examples. Record settings and one failure case. |

## Extend an existing study

| Resource | Try this |
| --- | --- |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | Start with a lesson exercise. Write a simple acceptance test before changing the example. |
| [Datawhale LLM Cookbook](https://github.com/datawhalechina/llm-cookbook) | Try a Chinese example on two fixed inputs and document how the responses differ. |
| [LLMs from Scratch](https://github.com/rasbt/LLMs-from-scratch) | Recreate one attention calculation. Check a tensor shape against the corresponding chapter. |
| [LLM Course](https://github.com/mlabonne/llm-course) | Pick one prerequisite in the scientist path and implement its smallest example. |
| [nanochat](https://github.com/karpathy/nanochat) | Map a run from training to evaluation and estimate memory needs before allocating hardware. |
| [Prompt Engineering Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | Change one instruction with the examples and scoring rule held fixed. |
| [OpenAI Cookbook](https://github.com/openai/openai-cookbook) | Read one recipe and define its expected input, output and failure behavior before using an API. |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | Sketch a tool call, permissions and stopping condition for one task. |
| [OpenAI Evals](https://github.com/openai/evals) | Inspect one evaluation definition. Write a passing example and a near miss. |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | Trace a sample through the task and scorer. Check the transcript against the score. |
| [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness) | Pin the task, model revision, few-shot count and scoring convention for a comparison. |
| [RAGChecker](https://github.com/amazon-science/RAGChecker) | Separate an example where evidence was missing from one where the answer ignored available evidence. |

[Return to the research path](../README.en.md#from-a-question-to-a-report) · [Machine-readable catalog](../tools.yml)
