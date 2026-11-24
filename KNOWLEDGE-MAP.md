# Knowledge Map

**What to know**, by role. Tick items as you go; each section lists one good free resource.

Start with **0 + 1** for any coding test, then add the section for your target role.

---

## 0. Shared base (every role)

📝 Study notes & likely questions: [knowledge/00-shared-base.md](knowledge/00-shared-base.md)

- [ ] **Python in depth**: [Python docs tutorial](https://docs.python.org/3/tutorial/)
  - [ ] Lists, dicts, sets, comprehensions → [`guides/python-cheatsheet.md`](guides/python-cheatsheet.md)
  - [ ] Generators and `yield`
  - [ ] Decorators, context managers (`with`)
  - [ ] Type hints, `dataclasses`
  - [ ] Threads vs processes vs `asyncio`; what the GIL is
- [ ] **SQL**: [SQLBolt](https://sqlbolt.com/)
  - [ ] `JOIN`s (inner, left, self)
  - [ ] `GROUP BY` / `HAVING`
  - [ ] Window functions (`ROW_NUMBER`, `RANK`, `LAG`)
  - [ ] Subqueries vs CTEs (`WITH`)
- [ ] **Tools**: [MIT Missing Semester](https://missing.csail.mit.edu/)
  - [ ] Git: branch, merge, rebase, resolve conflicts
  - [ ] Linux shell basics
  - [ ] Unit tests with `pytest`
- [ ] **Complexity**: state the time and space cost of anything you write

## 1. Data structures & algorithms

- [ ] The 12 patterns → [`patterns/`](patterns/)
- [ ] Extra for SWE roles: [NeetCode roadmap](https://neetcode.io/roadmap)
  - [ ] Dynamic programming (knapsack, LIS, edit distance)
  - [ ] Backtracking (subsets, permutations)
  - [ ] Union-find, tries, Dijkstra

---

## 2. ML engineer

📝 Study notes & likely questions: [knowledge/01-ml-engineer.md](knowledge/01-ml-engineer.md)

- [ ] **ML fundamentals**: [Google ML Crash Course](https://developers.google.com/machine-learning/crash-course)
  - [ ] Bias–variance, overfitting, regularisation (L1/L2, dropout)
  - [ ] Train / validation / test splits, cross-validation, data leakage
  - [ ] Feature engineering, scaling, handling missing values
- [ ] **Classic models**: [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html)
  - [ ] Linear & logistic regression
  - [ ] Decision trees, random forests, gradient boosting (XGBoost)
  - [ ] k-means, PCA
- [ ] **Metrics**
  - [ ] Precision, recall, F1, confusion matrix
  - [ ] ROC-AUC vs PR-AUC (and when to use which)
  - [ ] RMSE / MAE; imbalanced data strategies
- [ ] **Deep learning**: [Dive into Deep Learning (d2l.ai)](https://d2l.ai/)
  - [ ] Backpropagation, optimizers (SGD, Adam), learning rate schedules
  - [ ] Batch norm, dropout, initialisation
  - [ ] CNNs, RNNs, transformers & attention
  - [ ] Generative models: VAEs, GANs, diffusion
- [ ] **Math**: [Mathematics for Machine Learning (free book)](https://mml-book.github.io/)
  - [ ] Gradients & chain rule
  - [ ] Probability, Bayes, maximum likelihood
  - [ ] Matrix operations, eigenvectors
- [ ] **Code from scratch** (common interview ask)
  - [ ] NumPy & Pandas fluency
  - [ ] Implement k-means, logistic regression, attention in NumPy
- [ ] **MLOps**: [Made With ML](https://madewithml.com/)
  - [ ] Training → serving pipeline
  - [ ] Experiment tracking, model versioning
  - [ ] Monitoring, data/model drift

## 3. AI engineer (LLM applications)

📝 Study notes & likely questions: [knowledge/02-ai-engineer.md](knowledge/02-ai-engineer.md)

- [ ] **How LLMs work**: [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) · [Karpathy: Neural Networks Zero to Hero](https://karpathy.ai/zero-to-hero.html)
  - [ ] Tokenization, embeddings
  - [ ] Self-attention, context window
  - [ ] Temperature, top-p, sampling
- [ ] **RAG**: [Hugging Face LLM course](https://huggingface.co/learn/llm-course)
  - [ ] Chunking → embeddings → vector DB → retrieval → prompt
  - [ ] Re-ranking, hybrid search (keyword + vector)
  - [ ] Failure modes and how to evaluate a RAG system
- [ ] **Prompting & tool use**: [Anthropic prompt engineering guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
  - [ ] Few-shot, chain-of-thought, structured (JSON) output
  - [ ] Function / tool calling
- [ ] **Agents**
  - [ ] Tool-use loops, planning, memory
  - [ ] Multi-agent setups
  - [ ] When an agent is overkill vs a simple pipeline
- [ ] **Fine-tuning**
  - [ ] Prompting vs RAG vs fine-tuning: when to use which
  - [ ] LoRA / PEFT, instruction tuning
- [ ] **Evaluation & safety**
  - [ ] LLM evals (golden sets, LLM-as-judge)
  - [ ] Hallucinations, guardrails, prompt injection
- [ ] **Production**
  - [ ] Serve a model with FastAPI + Docker
  - [ ] Latency vs cost, caching, streaming, rate limits
- [ ] **Consulting angle**
  - [ ] Turn a business problem into an AI solution (and say when *not* to use AI)
  - [ ] Explain a technical system to a non-technical client in 2 minutes

## 4. Software engineer

📝 Study notes & likely questions: [knowledge/03-software-engineer.md](knowledge/03-software-engineer.md)

- [ ] **System design**: [System Design Primer](https://github.com/donnemartin/system-design-primer)
  - [ ] Load balancers, caching (Redis), CDNs
  - [ ] SQL vs NoSQL, indexing, sharding, replication
  - [ ] Message queues (Kafka), CAP theorem
  - [ ] Classic exercises: URL shortener, rate limiter, chat app, news feed
- [ ] **OOP & clean code**
  - [ ] SOLID principles
  - [ ] Design patterns: factory, singleton, observer, strategy
- [ ] **Web & APIs**
  - [ ] REST vs gRPC, HTTP methods & status codes
  - [ ] Auth: OAuth, JWT; idempotency
- [ ] **Concurrency**
  - [ ] Race conditions, locks, deadlocks
  - [ ] Async I/O vs threads
- [ ] **DevOps & cloud**
  - [ ] Docker, CI/CD, Kubernetes basics
  - [ ] Core services of one cloud (AWS / GCP / Azure)

---

## 5. Behavioural (every role)

📝 Study notes & likely questions: [knowledge/04-behavioural.md](knowledge/04-behavioural.md)

- [ ] "Tell me about yourself" in 90 seconds
- [ ] Your main project / thesis: a 2-minute and a 10-minute version
- [ ] 5 STAR stories (Situation, Task, Action, Result):
  - [ ] A hard technical problem you solved
  - [ ] A conflict in a team
  - [ ] A failure and what you learned
  - [ ] Leading or taking initiative
  - [ ] Explaining something complex simply
- [ ] "Why this company / why this role / why now"
