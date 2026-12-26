# World models for language and coding agents: research papers

For a language agent, a world model predicts what the environment does next: what a command prints, which tests pass, or what a page shows after a click.

This page goes deeper than the [general world models list](world-models.md). It has 28 papers, notes on seven of them, and related talks. Last updated December 26, 2026.

## What the papers suggest

- **Simulators can train useful agents.** SWE-World and Qwen-AgentWorld both report gains on real benchmarks after training in simulation.
- **Simulators still make mistakes, and false successes are risky.** Agents can learn to exploit a simulator that wrongly reports success.
- **Accurate prediction isn't enough.** In one study, most agents did no better on average with a simulator to consult, even though it was an exact copy of the environment.
- **What you predict matters.** PreVision reports that forecasting test results helped a coding agent, but forecasting the next tool output didn't. ECHO, in a different setup, got gains from predicting terminal output. The question is open.

## Where to start

| If you want to | Read |
| --- | --- |
| Get an overview | [Bridging the Agent-World Gap](https://arxiv.org/abs/2606.09032) |
| Train a coding agent without containers | [SWE-World](https://arxiv.org/abs/2602.03419) |
| Add a small change to an existing RL setup | [ECHO](https://arxiv.org/abs/2605.24517) |
| Decide what a coding agent should predict | [PreVision](https://arxiv.org/abs/2612.04946) |
| Decide how far to trust a simulator | [Which World-Model Errors Matter](https://arxiv.org/abs/2611.36982) |

## Coding agents

| Date | Paper | What it reports |
| --- | --- | --- |
| 2025-09 | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | Trains a 32B model on execution traces, so it can simulate Python code step by step. See [notes](#cwm). |
| 2026-02 | [SWE-World: Building Software Engineering Agents in Docker-Free Environments](https://arxiv.org/abs/2602.03419) | Replaces Docker execution and tests with learned models during training. See [notes](#swe-world). |
| 2026-02 | [Debugging code world models](https://arxiv.org/abs/2602.07672) | Finds two main failures: long traces use up the token budget, and string values are hard to track. |
| 2026-05 | [ECHO: Terminal Agents Learn World Models for Free](https://arxiv.org/abs/2605.24517) | Trains an agent to predict terminal output during ordinary RL. See [notes](#echo). |
| 2026-10 | [Software World Models: From Consequence Prediction to Decision Value](https://arxiv.org/abs/2610.04940) | Predicts which downstream components a code change breaks. Complements dependency graphs, which miss some couplings. |
| 2026-10 | [ANTE: Anticipate, Then Execute](https://arxiv.org/abs/2610.15368) | The agent states a prediction before each action, and real execution scores it. Beats a matched RL baseline by 6.2% on SWE-bench Verified. |
| 2026-10 | [MLE-World: Predicting Machine Learning Experiment Outcomes with a Learned World Model](https://arxiv.org/abs/2610.37175) | A 4B model predicts a training run's output without running it. Matches the real output on 77.9% of held-out programs. |
| 2026-12 | [Predict the Product, Not the Observation](https://arxiv.org/abs/2612.04946) (PreVision) | Forecasts whether the code passes official tests, not what the next tool call prints. See [notes](#prevision). |

## Simulated training environments

| Date | Paper | What it reports |
| --- | --- | --- |
| 2025-11 | [Simulating Environments with Reasoning Models for Agent Training](https://arxiv.org/abs/2511.01824) | LLMs simulate tool feedback without real APIs or test data. The fine-tuned open models surpass GPT-4o on τ²-Bench. |
| 2026-02 | [Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning](https://arxiv.org/abs/2602.10090) (AWM) | Generates 1,000 environments as code with databases, for more consistent state than LLM simulation. |
| 2026-04 | [Democratizing Tool Learning with Environments Fully Simulated by a Free 8B Language Model](https://arxiv.org/abs/2604.17739) (TRUSTEE) | An open 8B model simulates tasks, users, tools, and grading. Beats baselines that need more resources in most cases. |
| 2026-06 | [Qwen-AgentWorld: Language World Models for General Agents](https://arxiv.org/abs/2606.24597) | Simulates 7 agent domains for training. See [notes](#qwen-agentworld). |
| 2026-07 | [Simulate to Generalize: Scaling Stateful Supervision for API-calling Agents using LLM World Models](https://arxiv.org/abs/2607.16900) | Starts from a list of domain names, then generates APIs, tasks, and trajectories. Improves results in unseen environments. |
| 2026-10 | [From Traces to Agentic Worlds](https://arxiv.org/abs/2610.06100) (Trace2Env) | Rebuilds an environment from past interaction traces, with no training. Useful when the original system is unavailable. |
| 2026-11 | [Which World-Model Errors Matter for Training Language Agents?](https://arxiv.org/abs/2611.36982) | Finds which simulator errors harm learning, and checks those first. See [notes](#which-world-model-errors-matter). |

## Web and GUI agents

| Date | Paper | What it reports |
| --- | --- | --- |
| 2024-10 | [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/abs/2410.13232) | Predicts a short description of what changes on the page, not the whole page. |
| 2024-11 | [Is Your LLM Secretly a World Model of the Internet?](https://arxiv.org/abs/2411.06559) (WebDreamer) | Simulates the result of each web action before taking it. Competitive with tree search in sandboxes and 4–5 times more efficient. |
| 2026-09 | [Discriminative World Models for Web Agents](https://arxiv.org/abs/2609.02885) | Trains predictions to tell candidate actions apart. This ranks actions better than predicting the next page. |
| 2026-09 | [The GUI Is Not the State: Benchmarking Hidden-State Dependence in GUI World Models](https://arxiv.org/abs/2609.32679) | The same screen can lead to different outcomes, because the interface hides some state. |
| 2026-10 | [AdvSim2Real: Training Web Agents Against Adaptive Prompt Injection in a Web World Model](https://arxiv.org/abs/2610.08773) | Trains an agent against an adapting attacker in simulation. Task completion under an unseen attacker rises 33.6% relative to the base agent. |
| 2026-10 | [Right Screen, Wrong Transition: World Models as Verifiers for GUI Agents](https://arxiv.org/abs/2610.11942) | Uses a world model as a safety check: does this screen make sense after that action? |

## How agents learn and use world models

| Date | Paper | What it reports |
| --- | --- | --- |
| 2023-05 | [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) (RAP) | Uses one LLM as both the reasoner and the world model, with tree search to explore options. |
| 2025-12 | [From Word to World: Can Large Language Models be Implicit Text-based World Models?](https://arxiv.org/abs/2512.18832) | Finds that LLM world models help agents, but only with enough coverage of behavior and depending on the environment's complexity. |
| 2026-01 | [Current Agents Fail to Leverage World Model as Tool for Foresight](https://arxiv.org/abs/2601.03905) | Agents often ignore or misuse a simulator they can consult. See [notes](#current-agents-fail-to-use-foresight). |
| 2026-06 | [Bridging the Agent-World Gap: Language World Models for LLM-based Agents](https://arxiv.org/abs/2606.09032) | Survey: how to build, apply, and evaluate language world models. |
| 2026-08 | [How do World Models and Policies Compose in LLM Agents?](https://arxiv.org/abs/2608.30067) | World-model training and policy training change a model in largely complementary ways. |
| 2026-10 | [How To Train Your World Model: Fine-tuning vs RAG for LM-based World Modeling](https://arxiv.org/abs/2610.02542) | Fine-tuning gives higher rewards in 15 of 20 settings. Retrieval needs less data, and a hybrid does best. |
| 2026-12 | [CoWISE: Jointly Training LLM Agents and World Models to Express and Use World Information](https://arxiv.org/abs/2612.18226) | Lets task success decide what the world model predicts, instead of copying the next observation. |

## Notes on seven papers

These notes come from reading the main results pages, not every page.

### CWM

- **Method:** trains on more than 120 million traced Python functions, plus agent sessions in Docker.
- **Result:** 53.9% on SWE-bench Verified, or 65.8% with extra attempts at test time.
- **Limit:** simulating the full trace scored 87.7% on CruxEval output prediction. Ordinary reasoning scored 94.3%, but used 1,164 tokens instead of 497. The authors describe the benefits as first steps.

### SWE-World

- **Method:** real file operations stay real. One model predicts the output of commands, and another predicts the test results.
- **Result:** training on simulated sessions matched training on Docker sessions (52.2% compared with 51.4% on SWE-bench Verified). RL and choosing the best of eight attempts raised a similar model to 68.2%.
- **Limit:** the best test-result model was right 77% of the time. When a fixed agent got simulated output instead of Docker output, its score fell from 68.4% to 60.2%. A weaker reward model led to reward hacking.

### ECHO

- **Method:** adds one loss term, so the agent also learns to predict the terminal output that its own commands cause. It needs no extra rollouts.
- **Result:** Terminal-Bench 2.0 scores rose from 2.70% to 5.17% (Qwen3-8B) and from 5.17% to 10.79% (Qwen3-14B).
- **Limit:** absolute scores are low, and the benchmark has 89 tasks. For a model already trained on expert demonstrations, the score barely moved (7.64% to 7.87%). Too much weight on the new loss harmed training.

### PreVision

- **Method:** writes verified forecasts of test results and program behavior into the agent's reasoning during training.
- **Result:** task success rose 10.4 points on one benchmark and 7.7 on another. Forecasting the next observation instead scored below the baseline.
- **Why:** local test results disagreed with the hidden official results at 56% of the 975 points checked.
- **Limit:** tests one base model, and needs environments that can run the official tests.

### Qwen-AgentWorld

- **Method:** trains simulators on more than 10 million interaction trajectories, across tools, search, terminals, coding, web, Android, and desktop.
- **Result:** agents improved most when the simulator followed instructions to create specific difficulties, such as partial results. On MCPMark, the score rose from 21.5 to 33.8 with that control and to 24.6 without it.
- **Limit:** without control, Tool Decathlon fell from 32.4 to 31.5. The direct comparison with real training (50.3% compared with 45.6%) covers one search benchmark and the first 60 training steps. Factual accuracy was the simulators' weakest dimension.

### Which World-Model Errors Matter

- **Method:** compares training in real, simulated, and mixed environments, and spends real checks where errors matter most.
- **Result:** in WebShop, training only in simulation reached 56.5%, compared with 63.5% for real execution. Mixed training reached 64.5–68.5% with 40% fewer real runs.
- **Why:** false successes were 2.9–10.9 times as frequent as false failures, and grew during training. In ALFWorld, false failures dominated instead.
- **Limit:** many runs used one random seed, and the planned final comparison wasn't statistically significant.

### Current Agents Fail to Use Foresight

- **Method:** gives nine vision-language models an optional simulator. In the agent tasks, it was an exact copy of the environment.
- **Result:** average success in agent tasks fell for six models, stayed flat for one, and rose slightly for two. Forcing every model to simulate made results worse.
- **Limit:** the tasks are games, navigation, and robot manipulation, not coding. Each case ran once.

## Before you build

These suggestions are inferences from the notes, not tested recipes:

1. **Keep cheap actions real.** Simulate only what is slow or costly to run.
2. **Check simulated successes against real execution,** and keep checking as the agent improves.
3. **Measure task success, not only prediction accuracy.**
4. **Always evaluate in the real environment.**

## Related talks

| Talk | Connection |
| --- | --- |
| [Code World Model: Building World Models for Computation – Jacob Kahn, FAIR Meta](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=261s) (2025-12-17) | Explains CWM. |
| [Reinforcement Learning without Verifiable Rewards — Will Brown, Prime Intellect](https://www.youtube.com/watch?v=AQv3qRCG6Gw&t=988s) (2026-08-18) | Discusses ECHO, and why learning from environment output adds information that RL alone misses. |
| [From Agent Traces to Agent Simulations — Rustem Feyzkhanov, Snorkel AI](https://www.youtube.com/watch?v=Ib5t2RLtxvM&t=503s) (2026-08-18) | Shows the hand-built alternative: a "mini production" environment with mocked services and simulated users. |
| [Hard Won Lessons from Building Effective AI Coding Agents – Nik Pash, Cline](https://www.youtube.com/watch?v=I8fs4omN1no&t=363s) (2025-12-12) | Turns real coding tasks into containerized training environments. Says the work fell from about 16 hours to under 20 minutes per task. |
| [Continual Learning for AI Agents: From Failures to Durable Improvements - Soheil Feizi, RELAI](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=298s) (2026-07-04) | Turns logged failures into simulations, and covers when to mock tools. |

## About this list

- **Selection:** the papers came from alphaXiv searches and from citations in the papers. It's a starting point, not a systematic review.
- **Summaries:** an AI wrote the tables from arXiv abstracts, and the notes from selected pages. Results are the authors' own claims, so read a paper before you rely on it.
- **Status:** dates show the first arXiv version. Many 2026 papers are recent preprints that might not be peer reviewed.
