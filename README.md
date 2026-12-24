<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/film/hero-still.png"/>
  <img src="assets/film/hero.webp" width="100%" alt="Karthick Raja M. Applied LLM research, built for production. A film on black: a rain of tokens gathers into the name, and a wide funnel of context narrows into one thin stream: 60 to 85% fewer tokens out. 9 PyPI packages, 8 VS Code extensions, the EFA paper, a 24.5M-parameter LLM."/>
</picture>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/film/stats-still.png"/>
  <img src="assets/film/stats.webp" width="100%" alt="36,190+ total downloads, 9 PyPI packages, 8 VS Code extensions, 96.2% all-pass on MT-Bench for the EFA paper."/>
</picture>

Lead AI/ML Engineer at Appian, in Chennai. The 36,190 is 30,504 downloads on PyPI plus 5,686 installs on the VS Code marketplace. The 96.2% is the all-pass rate of the EFA paper on MT-Bench. There is also a 24.5M-parameter LLM, trained from scratch.

## Nine packages, one loop

An agent loop leaks tokens at every stage, and none of those stages is observable by default. Each package below is one stage made cheap, or made visible, and they compose. Most agent stacks throw the run away. This one feeds it back.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/film/loop-still.png"/>
  <img src="assets/film/loop.webp" width="100%" alt="One stream of tokens runs through four stages: 01 shrink what goes in, 02 do not call twice, 03 run it the same way twice, 04 keep what happened."/>
</picture>

**01 Shrink what goes in**

- [**context-rainbow**](https://pypi.org/project/context-rainbow/) · [source](https://github.com/karthyick/context-rainbow). Color-aware context routing: progressive knowledge loading, not bulk stuffing
- [**distill-json**](https://pypi.org/project/distill-json/) · [source](https://github.com/karthyick/DISTILL). Lossless JSON compression for LLM payloads: 60 to 85% token reduction, 6.6× ratio
- [**rubricon**](https://pypi.org/project/rubricon/). Specification-first generation: write the rubric, then generate against it
- [**tokless**](https://pypi.org/project/tokless/). Lossless token compression for knowledge docs and agent skills: fewer tokens in, the exact original back

**02 Don't call twice**

- [**semantic-llm-cache**](https://pypi.org/project/semantic-llm-cache/) · [source](https://github.com/karthyick/prompt-cache). Cache by meaning, not by string: one decorator, 20 to 40% of calls never leave

**03 Run it the same way twice**

- [**auto-any**](https://pypi.org/project/auto-any/). Browser and task automation that replays: every run is a signed receipt
- [**langgraph-crosschain**](https://pypi.org/project/langgraph-crosschain/) · [source](https://github.com/karthyick/langgraph-crosschain). Direct node-to-node communication across separate LangGraph chains

**04 Keep what happened**

- [**tracemaid**](https://pypi.org/project/tracemaid/) · [source](https://github.com/karthyick/tracemaid). OpenTelemetry traces become Mermaid diagrams you can actually read
- [**clinotes**](https://pypi.org/project/clinotes/) · [source](https://github.com/karthyick/clinotes). Git-native project memory for coding agents: decisions as Markdown, MCP-ready

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/film/line-still.png"/>
  <img src="assets/film/line.webp" width="100%" alt=""/>
</picture>

## Research and models

**[Evaluation-First Generation (EFA paper)](https://github.com/karthyick/evaluation-first-attention/blob/main/paper/EFA_Paper_Final.pdf)**. Specification-driven LLM output quality through dynamic rubric conditioning and iterative criteria refinement. The rubric is produced first and conditions the generation itself: 96.2% all-pass on MT-Bench against 92.5% for the best baseline. `rubricon` is the reference implementation ([code](https://github.com/karthyick/evaluation-first-attention)).

**[llm_tinystories](https://github.com/karthyick/llm_tinystories)**. A 24.5M-parameter Transformer trained from scratch: custom 10K-vocab tokenizer, 8.65 perplexity, 100% article-generation accuracy. Trained locally on an RTX 5090, to prove how far a small model gets on a well-shaped domain.

**Domain SLM distillation**. Compressing large general models into small domain-specific ones. Same thesis as the packages: the same answer for less.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/film/line-still.png"/>
  <img src="assets/film/line.webp" width="100%" alt=""/>
</picture>

## Editor tools

| VS Code extension | What it does | Installs |
|---|---|---|
| [**Python Venv Activator**](https://marketplace.visualstudio.com/items?itemName=krextensions.venv-activator) | Activates the right venv the moment you open the folder | 2,883 |
| [**Code to Flowchart**](https://marketplace.visualstudio.com/items?itemName=krextensions.code-to-flowchart) | Turns the function under your cursor into an interactive flowchart | 2,573 |
| [Code2Summarize](https://marketplace.visualstudio.com/items?itemName=krextensions.code2summarize) · [Code2PR](https://marketplace.visualstudio.com/items?itemName=krextensions.code2pr) · [Code2Assist](https://marketplace.visualstudio.com/items?itemName=krextensions.code2assist) · [Folder Structure Creator](https://marketplace.visualstudio.com/items?itemName=krextensions.folder-structure-creator) · [Shared Venv Activator](https://marketplace.visualstudio.com/items?itemName=krextensions.shared-venv-activator) · [Package to Flowchart](https://marketplace.visualstudio.com/items?itemName=krextensions.package-to-flowchart) | Six smaller editor tools | 232 |

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/film/line-still.png"/>
  <img src="assets/film/line.webp" width="100%" alt=""/>
</picture>

## Stack

Python, PyTorch, LangChain, LangGraph, MCP, Ollama, Hugging Face, PEFT (LoRA, QLoRA), FAISS, pgvector, OpenTelemetry, MLflow. FastAPI, .NET, Node.js, Postgres, Redis, Docker, Kubernetes, Azure, AWS. React, TypeScript, Tailwind, three.js. The films on this page are rendered from `scene/index.html`.

Certified: Azure AZ-900, AI-900, DP-900, PL-900. Executive PG in AI and ML.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/film/line-still.png"/>
  <img src="assets/film/line.webp" width="100%" alt=""/>
</picture>

## A year of commits

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-night-rainbow.svg"/>
  <img src="profile-3d-contrib/profile-season.svg" width="100%" alt="3D contribution calendar for the last year"/>
</picture>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/film/line-still.png"/>
  <img src="assets/film/line.webp" width="100%" alt=""/>
</picture>

## Find me

[Portfolio](https://karthyick.github.io) · [LinkedIn](https://www.linkedin.com/in/karthyick/) · [Email](mailto:karthickrajam18@gmail.com) · [aichargeworks.com](https://aichargeworks.com), my R&D lab, where everything above gets tried first.

Happy to talk about agent reliability, token economics, small-model training, or anything above that you think is wrong.
