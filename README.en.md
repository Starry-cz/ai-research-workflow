# AI Research Workflow

[简体中文](README.md) · **English**

Learn AI research by trying to overturn a result. Start with eight predictions on a CPU, then use the same questions to check a paper, compare models and write a report someone else can verify.

[Run locally](#run-locally) · [Research path](#from-a-question-to-a-report) · [Resources](docs/RESOURCES.en.md) · [Report template](#one-page-report) · [Codex Skill](#use-the-codex-skill)

## Same models. Different winner. Why?

One model predicts the next letter from overall frequencies. The other also sees the preceding letter. Both train on the same four words. **How many of eight letters need to repeat for context to help?**

**[Try it in Colab](https://colab.research.google.com/github/Starry-cz/ai-research-workflow/blob/main/examples/model-ranking.ipynb)** · [Read the worked notebook on GitHub](examples/model-ranking.ipynb)

![Mean log loss for two models. The frequency baseline wins at two repeats. The model with context wins at six.](examples/model-ranking.png)

Lower is better. In step 3, change `k` from 4 to 5 and rerun the cell. Look at the sign of the difference. If a paper showed only the right-hand result, what would you ask the authors?

## Run locally

With Git and Python 3.10+ installed, run these commands in a terminal. The scripts use the standard library. No GPU, account, training download or API key is needed.

```sh
git clone https://github.com/Starry-cz/ai-research-workflow.git
cd ai-research-workflow
python skills/ai-research-workflow/scripts/character_baseline.py --case repeat
python skills/ai-research-workflow/scripts/character_baseline.py --case switch
```

If your interpreter is named `python3`, use that name throughout. Each example scores the same eight positions for both models. A repeat means that two consecutive letters in a word match.

| Test set | Mean negative log likelihood in nats ↓ |
| --- | --- |
| 6 repeats | Frequency 0.693147 · **Context 0.578752** |
| 2 repeats | **Frequency 0.693147** · Context 0.925325 |

**Change one thing.** Build eight independent letter pairs. Keep the target letters fixed at four of each kind. Change just one preceding letter between these two runs.

```sh
python skills/ai-research-workflow/scripts/character_baseline.py --repeats 4
python skills/ai-research-workflow/scripts/character_baseline.py --repeats 5
```

The context model assigns 2/3 to a repeat and 1/3 to a switch. The baseline always assigns 1/2. A mistaken preference for a repeat costs more than a correct preference saves. That is why splitting the cases evenly still favors the baseline.

**Try it on your own work.** Before comparing two systems, choose one plausible source of variation, such as input length. Record group sizes and paired scores alongside the overall result. If you discovered a pattern after reading the scores, label it exploratory and check it on fresh data.

## From a question to a report

Start at the first row where you cannot yet show the evidence. Each row leaves something the next person can check.

| Stage | What to keep |
| --- | --- |
| 1 · Question | Name a population, a baseline and a metric. Write the result that would change your mind. |
| 2 · Prior work | Pick one table row. Save its paper version, split, units and the claim it supports. |
| 3 · Reproduction | Match that row to a code revision and command. Mark whether you replotted, evaluated saved weights or retrained. |
| 4 · Evaluation | Identify the independent unit and freeze the split. Give both methods the same selection rule and budget. |
| 5 · Experiment | Save the command, environment, configuration, seed and raw predictions for each run, including failures. |
| 6 · Analysis | Compare paired results, variation across runs and one failure case. Separate planned checks from new hypotheses. |
| 7 · Report | Link each claim to an artifact. Ask a peer to rerun the smallest check from a clean directory. |

### Practice a run you can audit

This separate exercise teaches record keeping on synthetic data. Run it from the repository root with the same interpreter. Choose a fresh output directory each time. Use the same directory in both commands.

```sh
python examples/first-workflow-drill/train.py --config examples/first-workflow-drill/configs/debug.json --output-dir examples/first-workflow-drill/results/my-debug
python examples/first-workflow-drill/verify_first_run.py --run-dir examples/first-workflow-drill/results/my-debug
```

Look for `PASS`. Open `config.snapshot.json`, `environment.json`, `run.log` and `metrics.json`. Which interpreter ran the experiment? Which setting produced the score? Passing this check confirms the run record. A claim about model quality still needs a fair comparison.

### One-page report

Copy this block into your lab notes. Leave unknown fields open.

```markdown
# [Claim under test]

- I expected … because …
- I would change my mind if …
- Source and version (paper, table, code, data) …
- Baseline and proposed change …
- What stayed fixed (split, metric, budget, selection) …
- Command, environment, seed and artifact path …
- Scores, units, sample counts and variation …
- One failure or alternative explanation …
- What the evidence supports and where it stops …
- My decision, any AI assistance and the next check …
```

**Example.** With six repeats in eight positions, using the previous letter reduced mean log loss from 0.693 to 0.579 nats. With two repeats it raised loss to 0.925. The test mix changed the ranking for these two fitted models. We still need to measure the mix in any real application.

## Use the Codex Skill

Copy the entire [ai-research-workflow folder](skills/ai-research-workflow) to your personal Codex skills directory. Keep the subfolders together. The bundled exercise runs independently of this repository. Try one request at a time.

```text
$ai-research-workflow Teach me in English. Ask for my prediction before you run the character experiment. Give me a new case to explain.

$ai-research-workflow Trace Table 2 to an evaluation command. Mark which inputs I have and which are missing.

$ai-research-workflow Check whether these runs had equal tuning budgets. Write the narrowest conclusion the logs support.
```

## Where to go next

- **Choose a task** in the [English resource guide](docs/RESOURCES.en.md). Each entry suggests something small to produce.
- **Read the full guides in Chinese** for [methods](docs/BEGINNER_METHODS_AND_TOOLS_KB.md), [worked research projects](docs/CORE_RESEARCH_WORKFLOW.md) and [templates](templates/README.md).
- **[Report a confusing step](https://github.com/Starry-cz/ai-research-workflow/issues/new?template=english-feedback.yml)** or [suggest a correction](CONTRIBUTING.md). Remove private data and credentials first.
