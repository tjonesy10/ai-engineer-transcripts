# World models: research papers

A world model predicts how an environment changes, often in response to an action. An agent can use one to plan, or to practice without touching the real environment.

This list has 31 papers, each linked to arXiv, and the AI Engineer talks that discuss the same ideas. Last updated December 26, 2026.

## Start here

Read these five first:

1. [Recurrent World Models Facilitate Policy Evolution](https://arxiv.org/abs/1809.01999): the basic idea.
2. [DreamerV3](https://arxiv.org/abs/2301.04104): the idea working across many tasks.
3. [Genie](https://arxiv.org/abs/2402.15391): playable worlds learned from video.
4. [Qwen-AgentWorld](https://arxiv.org/abs/2606.24597): world models for language agents.
5. [How Far is Video Generation from World Model](https://arxiv.org/abs/2411.02385): the case for skepticism.

## Learn a model, then plan or practice in it

| Date | Paper | What it reports |
| --- | --- | --- |
| 2018-09 | [Recurrent World Models Facilitate Policy Evolution](https://arxiv.org/abs/1809.01999) | An agent trains entirely inside its own learned simulation, then transfers to the real environment. |
| 2018-11 | [Learning Latent Dynamics for Planning from Pixels](https://arxiv.org/abs/1811.04551) (PlaNet) | Plans in a compact learned space from images alone, using far fewer episodes than model-free methods. |
| 2019-11 | [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) (MuZero) | Predicts only what planning needs: reward, policy, and value. Matches AlphaZero without knowing the rules. |
| 2023-01 | [Mastering Diverse Domains through World Models](https://arxiv.org/abs/2301.04104) (DreamerV3) | One configuration handles more than 150 tasks, including collecting diamonds in Minecraft from scratch. |
| 2023-10 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | One set of hyperparameters works across 104 control tasks. A single 317M-parameter agent performs 80 tasks. |
| 2025-09 | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) (Dreamer 4) | Obtains Minecraft diamonds from offline data only. The world model runs in real time on one GPU. |

## Predict representations instead of pixels

| Date | Paper | What it reports |
| --- | --- | --- |
| 2024-11 | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/abs/2411.04983) | Predicts future DINOv2 features, then plans toward a goal without demonstrations or reward modeling. |
| 2025-06 | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | Pretrains on more than 1 million hours of video, then uses under 62 hours of robot video to plan on real arms. |
| 2026-04 | [Hierarchical Planning with Latent World Models](https://arxiv.org/abs/2604.03208) (HWM) | Plans at several timescales. Real robot pick-and-place succeeds 70% of the time, compared with 0% for single-level planning. |
| 2026-10 | [H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning](https://arxiv.org/abs/2610.06805) | Each level learns its own space and predicts farther ahead. Success on Visual AntMaze rises from 18% to 73%. |

## Generate interactive worlds

| Date | Paper | What it reports |
| --- | --- | --- |
| 2024-02 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Learns controllable worlds from unlabeled internet videos, with no action labels. |
| 2024-05 | [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) (DIAMOND) | Shows that better visual detail in the world model can improve the agent trained in it. |
| 2024-08 | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) (GameNGen) | Simulates DOOM with a neural model at 20 frames per second. |
| 2025-01 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | Provides open-weight world models that developers can fine-tune for robots and other physical systems. |
| 2026-08 | [Code World Model: Coding Agent as World Brain](https://arxiv.org/abs/2608.25927) | A coding agent keeps the world's state in code, and a video model draws it. Unrelated to Meta's CWM. |

## World models for language and coding agents

These are highlights. For 28 papers with notes on the key ones, see [World models for language and coding agents](world-models-for-agents.md).

| Date | Paper | What it reports |
| --- | --- | --- |
| 2023-05 | [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) (RAP) | Uses one LLM as both the reasoner and the world model, with tree search to explore options. |
| 2024-11 | [Is Your LLM Secretly a World Model of the Internet?](https://arxiv.org/abs/2411.06559) (WebDreamer) | Simulates the result of each web action before taking it. Competitive with tree search in sandboxes and 4–5 times more efficient. |
| 2025-09 | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | Trains a 32B model on execution traces, so it can simulate Python code step by step. |
| 2025-12 | [From Word to World: Can Large Language Models be Implicit Text-based World Models?](https://arxiv.org/abs/2512.18832) | Finds that LLM world models help agents, but only with enough coverage of behavior and depending on the environment's complexity. |
| 2026-06 | [Qwen-AgentWorld: Language World Models for General Agents](https://arxiv.org/abs/2606.24597) | Simulates 7 agent domains. Reports that training in simulation can beat training only in real environments. |
| 2026-11 | [Which World-Model Errors Matter for Training Language Agents?](https://arxiv.org/abs/2611.36982) | Simulator errors are common and mostly false successes. Checking the errors that most affect learning works better than random checks. |

## Test whether a model understands its world

| Date | Paper | What it reports |
| --- | --- | --- |
| 2022-10 | [Emergent World Representations](https://arxiv.org/abs/2210.13382) (Othello-GPT) | Finds an internal board state in a model trained only to predict legal Othello moves. |
| 2024-06 | [Evaluating the World Model Implicit in a Generative Model](https://arxiv.org/abs/2406.03689) | Models that pass standard tests can still hold incoherent world models, which break on slightly different tasks. |
| 2024-11 | [How Far is Video Generation from World Model: A Physical Law Perspective](https://arxiv.org/abs/2411.02385) | Video models copy the closest training example instead of learning physical rules. Scaling alone isn't enough. |
| 2026-05 | [WBench: A Comprehensive Multi-turn Benchmark for Interactive Video World Model Evaluation](https://arxiv.org/abs/2605.25874) | Tests 20 models on five dimensions. None is strong on all of them. |
| 2026-10 | [A Plausible Future Is Not a Causal Future](https://arxiv.org/abs/2610.15562) (CausalCascade) | Tests nine video models on chains of cause and effect. They respond weakly when the physical setup changes. |
| 2026-10 | [WorldOracle: Benchmarking Action-Conditioned World Models against Real-World Executions](https://arxiv.org/abs/2610.18826) | Compares predicted robot outcomes with what happened in the real world, including failures. |

## Surveys and definitions

| Date | Paper | Use it for |
| --- | --- | --- |
| 2026-04 | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) | Robot policies, learned simulators, and datasets |
| 2026-05 | [Towards Interactive Video World Modeling](https://arxiv.org/abs/2606.01164) | Control, memory, and real-time response in video worlds |
| 2026-06 | [World Action Models: A Survey](https://arxiv.org/abs/2606.20781) | How world models differ from video generators and robot policies |
| 2026-07 | [A Definition and Roadmap for World Models](https://arxiv.org/abs/2607.06401) | What the term means, given that researchers don't agree |

## Related talks

| Talk | Connection |
| --- | --- |
| [Code World Model: Building World Models for Computation – Jacob Kahn, FAIR Meta](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=261s) (2025-12-17) | Explains CWM: predicting a program's execution without running it. |
| [World Models Need Causality, Not Pretty Pixels — Christopher Manning, Moonlake AI](https://www.youtube.com/watch?v=4Gqg0HVe-AY&t=1368s) (2026-10-18) | Argues that world models need abstract state and meaning, not only good-looking video. Pair with the evaluation papers. |
| [You Can't Tell What's Real Anymore — Cristóbal Valenzuela, Runway](https://www.youtube.com/watch?v=q4ITwvlFplQ&t=561s) (2026-11-18) | Argues the other side: that next-frame prediction, scaled enough, can become a simulation engine. |
| [How Google DeepMind is researching the next Frontier of AI for Gemini — Raia Hadsell](https://www.youtube.com/watch?v=zZsTVBXcbow&t=873s) (2026-04-18) | Describes the path from game-playing agents to Genie. |
| [Robots Will Be Trained on Video Games — Pim de Witte, General Intuition](https://www.youtube.com/watch?v=MpkARD5pq-M&t=443s) (2026-11-18) | Uses world models to generate training environments. |

For more, see the [world models topic page](../topics/world-models.md).

## About this list

- **Selection:** the papers came from alphaXiv searches, plus foundational papers looked up by title. It's a starting point, not a systematic review.
- **Summaries:** an AI wrote them from the arXiv abstracts, not the full papers. Results are the authors' own claims, so read a paper before you rely on it.
- **Status:** dates show the first arXiv version. Many 2026 papers are recent preprints that might not be peer reviewed.
