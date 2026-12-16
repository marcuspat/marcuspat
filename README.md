<div align="center">

![Marcus Patman — Public repositories, stars, forks and filtered public and private commits over 90 days](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/overview.svg?v=4)

Every day, [GitHub Actions](https://github.com/marcuspat/marcuspat/blob/main/.github/workflows/profile.yml) runs [a Python script in this repository](https://github.com/marcuspat/marcuspat/blob/main/scripts/profile.py) that combines public GitHub data with filtered commit counts to build the animated charts. The embedded demos are recordings of actual runs.

The [overview](https://github.com/marcuspat/marcuspat/blob/main/scripts/README.md) shows **90 days of commits** from all contributors on the default branches of @marcuspat’s public and private repositories. We exclude forks, known bots and recurring automated updates. All other metrics and project rows cover public repositories only.

**Los Angeles, CA · Principal Agentic & Platform Engineer**

I build autonomous multi-agent systems that let one engineer ship like a team.

[**Turbo Flow source**](https://github.com/marcuspat/turbo-flow) · **A developer tool for the age of AI-written code.**

[**Turbo Rig case study**](https://www.adventureonthewave.com/case-studies/turbo-rig) · A measured week operating Turbo Rig with coding agents.

[**Live Ancuria**](https://ancuria.com/) · I built and operate this bilingual real estate SaaS with AI-assisted listings and Mexican payments.

Technologies I’ve used in my projects

[Linux](https://www.kernel.org/) · [Rust](https://www.rust-lang.org) · [Python](https://www.python.org) · [Shell](https://www.gnu.org/software/bash) · [Docker](https://www.docker.com/) · [Kubernetes](https://kubernetes.io) · [AWS](https://aws.amazon.com) · [GCP](https://cloud.google.com)

[Terraform](https://www.terraform.io) · [GitHub Actions](https://github.com/features/actions) · [ArgoCD](https://argo-cd.readthedocs.io) · [Ansible](https://www.ansible.com/) · [GitLab CI](https://docs.gitlab.com/ci/) · [PostgreSQL](https://www.postgresql.org/)

[Claude](https://claude.ai) · [ChatGPT](https://chatgpt.com/) · [MCP](https://modelcontextprotocol.io/) · [Grafana](https://grafana.com/)

### [![Hire Me — Marcus Patman](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/hire.svg?v=4)](https://marcuspatman.space)

[Stars](https://github.com/marcuspat?tab=repositories&sort=stargazers) · [Crates](https://crates.io/users/marcuspat) · [Contributions](https://github.com/marcuspat) · [Website](https://marcuspatman.space)

`Autonomous Agent Orchestration` · `Multi-Agent Swarm Coordination` · `Cloud-Native Infrastructure` · `Rust Systems Tooling`

**Entry points** · [Turbo Rig](#the-turbo-rig-stack--a-devops-tool-for-ai-coding-agents) · [Turbo-Flow Stack](#the-turbo-flow-stack--a-developer-tool-for-ai-written-code) · [SaaS](#saas-in-production---real-estate-intelligence--ai-enhanced-functionality) · [Developer Tooling](#developer-tooling) · [Rust Crates](#published-rust-crates) · [Technical Reviews](#technical-reviews) · [Organizations](#organizations)

**Ecosystem sites** · [Adventure Wave Labs](https://www.adventurewavelabs.space) · [Turbo Flow](https://www.turboflow.online) · [Turbo Rig](https://turbo-rig.com)\
[Agentic Platform Engineering](https://www.agenticplatformengineering.com) · [Adventure on the Wave](https://www.adventureonthewave.com) · [Creando Tu Matrix](https://creandotumatrix.com) · [Ancuria](https://ancuria.mx)

</div>

---

## Choose your entry point

![Portfolio map from engineering goals to projects](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/entry.svg?v=4)

One portfolio, many ways in — start with the problem you want to solve. Every "Start here" is something you can actually open: a public repo, a live site, or a `cargo install`.

| I want to… | Start here | Then explore |
|---|---|---|
| Keep AI-written code out of `main` unreviewed | [**turbo-flow**](https://github.com/marcuspat/turbo-flow) — a developer tool: the rules layer with a fail-closed review gate cross-checked across model families, a written constitution, git-versioned memory | [Turbo Rig Kit](https://github.com/adventurewave-labs/turbo-rig) — the open-source successor to Turbo Flow |
| Let an agent operate a real system safely | [**Sentinel**](https://github.com/marcuspat/Sentinel) — Investigate → Plan → Approve → Act under a deny-by-default policy, with an operator gate and a hash-chained audit log | [codescope](https://github.com/adventurewave-labs/codescope) — the repo as a queryable graph, so the agent reads before it writes |
| Stop secrets before they ship | [**secret-scan**](https://github.com/adventurewave-labs/secret-scan) — 73 built-in rules, entropy and obfuscation detection, `cargo install secretscan` | [cargocrypt](https://github.com/marcuspat/cargocrypt) · [the Homebrew tap](https://github.com/marcuspat/homebrew-tap) |
| Install the Rust tooling | [**cargo-forge**](https://github.com/marcuspat/cargo-forge) — `cargo install cargo-forge`, 7 typed templates | [all 7 crates](#published-rust-crates) · [netrain](https://github.com/marcuspat/netrain) · [rustops](https://github.com/marcuspat/rustops) |
| See a real product in production | [**ancuria.com**](https://ancuria.com) — bilingual real-estate SaaS: Mexican payments end-to-end, AI listing drafts, RADAR quotes | [the technical deep-dive](https://ancuria-deep-dive.vercel.app) |
| Judge the operation by its evidence | [**Packt technical reviews**](#technical-reviews) since 2020 — seven titles reviewed across Rust, Go, Python and AI tooling | [the lab](#lab--demos) — deployed demos, not screenshots |
| Hire me | [**adventureonthewave.com**](https://www.adventureonthewave.com) — paid agentic AI & platform engineering sessions | [LinkedIn](https://linkedin.com/in/marcuspatman) · [marcuspatman.space](https://marcuspatman.space) |

`Gate` · `Map` · `Remember` · `Ship` · `Operate` — gate the diff (turbo-flow), map the codebase (codescope), remember across sessions (turbo-brain v2), ship the tool (7 crates), operate the product (Ancuria).

![Gate, map, remember, ship and operate with recent Turbo Flow activity](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/pipeline.svg?v=4)

[Turbo Rig analytics screenshot](assets/turbo-rig-analytics.jpg)

## The Turbo Rig Stack — A DevOps Tool for AI Coding Agents

![Turbo Rig — animated review loop and GitHub releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/rig.svg?v=4)

[Turbo Rig architecture diagram](https://github.com/marcuspat/marcuspat/blob/main/assets/turbo-rig-stack.svg)

[**Turbo Rig Kit**](https://github.com/adventurewave-labs/turbo-rig) is the public release of Turbo Rig, a DevOps tool for AI coding agents. It uses isolated Git worktrees, independent cross-model review, and a fail-closed gate. Humans control merges. The builder, reviewer, and reserve work under a shared constitution, with git-versioned memory and scheduled automations.

| Repository | Languages | Purpose |
|---|---|---|
| [**turbo-rig**](https://github.com/adventurewave-labs/turbo-rig) | Shell / Python | The open-source kit for setting up isolated work, review gates, and session handoffs in your own repo. |
| [**gate-run**](https://github.com/adventurewave-labs/gate-run) | Rust | Ships `gate-run` to run a follow-up action only after a gate succeeds, and `strand` to detect commits left behind by an early merge. |
| [**Turbo Brain v2**](https://github.com/adventurewave-labs/turbo-brain-v2) (private) | Python / Shell | A Git-backed Markdown vault that serves project context over read-only MCP. |

[Turbo Rig website](https://turbo-rig.com) · [Architecture deep dive](https://turbo-rig-deep-dive.vercel.app) · [Interactive 3D deep dive](https://turbo-rig-deep-dive-3d.vercel.app)

---

## The Turbo-Flow Stack — A Developer Tool for AI-Written Code

![Turbo Flow — animated review workflow and GitHub releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/flow.svg?v=4)

[Turbo Flow architecture diagram](https://github.com/marcuspat/marcuspat/blob/main/assets/turbo-flow-stack.svg)

| Tool | Lang | Purpose |
|---|---|---|
| [turbo-flow](https://github.com/marcuspat/turbo-flow) | Shell / Python | A developer tool — the rules layer for AI-written code (rig-lite): a fail-closed cross-model review gate, a written constitution, git-versioned memory, worktree isolation, secrets. Any harness, any repo. v1–4 were the agentic dev environment — 215+ MCP tools via [Ruflo v3.5](https://github.com/ruvnet/ruflo) by [ruvnet](https://github.com/ruvnet). Site: [turboflow.online](https://www.turboflow.online) |
| [turbo-flow-wizard](https://github.com/adventurewave-labs/turbo-flow-wizard) | Shell | Guided Interactive generator for project-specific CLAUDE.md configs. 12 app types, 7 methodologies, 19 feature sets. |
| [loopgen](https://github.com/adventurewave-labs/loopgen-rs) | Rust | Agentic loops for Claude Code — wizard, TOML configs, bash export, LOOP_STATUS protocol. Published on [crates.io](https://crates.io/crates/loopgen). |
| [turbo-brain-v2](https://github.com/adventurewave-labs/turbo-brain-v2) | Python / Shell | Owned knowledge vault for the agent stack — plain markdown in git, served read-only over MCP (`brain_search`, `brain_context`, `brain_verify`) to Claude Code, Cowork and Turbo Rig. Daily no-model triage, weekly budget-capped distill, monthly sweeps; every fact carries provenance citations agents can re-verify. *Private repo — v1.2.0.* |

### In motion

| ![Turbo Flow installation](https://raw.githubusercontent.com/marcuspat/marcuspat/main/demos/turbo-flow-demo.gif) | ![Wizard walkthrough](https://raw.githubusercontent.com/marcuspat/marcuspat/main/demos/turbo-flow-wizard-demo.gif) |
|:---:|:---:|
| [Turbo Flow installation](https://raw.githubusercontent.com/marcuspat/marcuspat/main/demos/turbo-flow-demo.gif) | [Wizard walkthrough](https://raw.githubusercontent.com/marcuspat/marcuspat/main/demos/turbo-flow-wizard-demo.gif) |

![Loopgen dry run](https://raw.githubusercontent.com/adventurewave-labs/loopgen-rs/main/demo.gif)

---

## SaaS in Production - Real Estate Intelligence & AI Enhanced Functionality

Not just infrastructure — I ship complete products. [**Ancuria**](https://ancuria.com) is a real-estate intelligence SaaS I built and operate in production for the Mexican market: subscription billing with Mexican payments end-to-end (card, SPEI, and cash via Conekta, plus CFDI invoicing), multi-tenant team management with role-based access control, a three-level AI assistant that drafts listings in Spanish and English and answers client chats, RADAR — four financial calculators over 45+ daily market indicators — and a CRM that fills itself while agents sell. Bilingual (ES/EN), installable PWA, dark mode, web push. Free tier with unlimited listings; paid plans $249–$699 MXN/month.

| Tool | Lang | Purpose |
|---|---|---|
| [**ancuria.com**](https://ancuria.com) | — | The live product — registrations, listings, AI assistant, RADAR quotes, and payments in production. *Private codebase — 399 merged PRs as of Sept 2026.* |
| [**Deep-dive**](https://ancuria-deep-dive.vercel.app) | — | Technical walkthrough: publish once → the agent network → AI descriptions → RADAR quotes → close. |
| [**Deep-dive 3D**](https://ancuria-deep-dive-3d.vercel.app) | — | The platform as an explorable 3D scene. |
| [**ChatGPT plugin**](https://chatgpt.com/plugins/plugin_asdk_app_6add634eed0481919dbf3a1a5b6a26c8) | — | Ancuria's MCP tools, published in the ChatGPT plugin directory — property and market data answered inside ChatGPT. |

### In motion

<div align="center">

![Watch the Ancuria walkthrough](https://raw.githubusercontent.com/marcuspat/marcuspat/main/demos/ancuria-demo.gif)

*Ancuria — a brand-new user on the live product: login, listing detail, Market Intelligence, the RADAR payment-plan quoter, plans*

</div>

Next.js 16 · React 19 · Prisma · PostgreSQL · Conekta · Banxico

---

## Developer Tooling

![Developer tooling — animated tool demos and GitHub releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/tools.svg?v=4)

[Tooling diagram](assets/developer-tooling.svg)

| Tool | Lang | Purpose |
|---|---|---|
| [cargo-forge](https://github.com/marcuspat/cargo-forge) | Rust | Rust project generator — 7 typed templates: CLI, API server, WebAssembly, game engine, embedded. |
| [netrain](https://github.com/marcuspat/netrain) | Rust | Matrix-style network packet monitor — real-time DDoS and port-scan detection in the terminal. |
| [Sentinel](https://github.com/marcuspat/Sentinel) | Rust | Safe agentic sysadmin — file operations, process control, network inspection with human-in-the-loop guardrails. |

### In motion

![Netrain packet monitor](https://raw.githubusercontent.com/marcuspat/netrain/main/demo.gif)

| ![Sentinel capabilities](https://raw.githubusercontent.com/marcuspat/Sentinel/main/demo.gif) | ![Cargo Forge project generator](https://raw.githubusercontent.com/marcuspat/cargo-forge/main/demo.gif) |
|:---:|:---:|
| [Sentinel capabilities](https://raw.githubusercontent.com/marcuspat/Sentinel/main/demo.gif) | [Cargo Forge project generator](https://raw.githubusercontent.com/marcuspat/cargo-forge/main/demo.gif) |

More tooling — `secret-scan`, `codescope`, and the rest of the lab — lives at [adventurewave-labs](https://github.com/adventurewave-labs).

---

### Lab / Demos

![Lab projects — animated lab pipeline and GitHub releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/lab.svg?v=4)

[Lab diagram](assets/lab-demos.svg)

Experiments, proofs of concept, and agentic demos.

| Repo | What it explores |
|---|---|
| [agentic-powered-golden-path-demo](https://github.com/adventurewave-labs/agentic-powered-golden-path-demo) | NL → GitOps deployment via golden-path workflows (ArgoCD + OpenRouter) |
| [AI-Kubernetes-API-Generator-Demo](https://github.com/adventurewave-labs/AI-Kubernetes-API-Generator-Demo) | NL → Kubernetes API generation |
| [agentic-devops-extravaganza](https://github.com/adventurewave-labs/agentic-devops-extravaganza) · [live demo](https://agentic-devops-extravaganza.vercel.app/) | Working demo of K8sGPT and Robusta running against a real Kubernetes API + GLM-4.5 LLM |
| [agentic-platform-engineering-extravaganza](https://github.com/adventurewave-labs/agentic-platform-engineering-extravaganza) · [live demo](https://agentic-platform-engineering-extravaganza.vercel.app/) | Golden path + Score → Crossplane + real OPA policy gates + an authz-gated MCP server — 42 policy violations without a platform, 0 with one |
| [aops-sre-pipeline](https://github.com/adventurewave-labs/aops-sre-pipeline) · [live demo](https://aops-sre-pipeline.vercel.app/) | Alert-driven autonomous SRE pipeline — Prometheus → n8n → Popeye → Dify-lite → Ollama → Slack |
| [gitops-progressive-delivery-demo](https://github.com/adventurewave-labs/gitops-progressive-delivery-demo) · [live demo](https://gitops-progressive-delivery-demo.vercel.app/) | Argo CD + Argo Rollouts + Prometheus + K8sGPT progressive delivery — a canary trips an SLO violation, an AI SRE diagnoses it, and the rollout auto-rolls back in ~20s |
| [moor](https://github.com/adventurewave-labs/moor) · [live demo](https://moor-devops-demo.vercel.app) | Desired-state control plane for docker-compose — OBSERVE → DIFF → PLAN → ACT drift detection with real auto-remediation against the live Docker Engine API |
| [cloudtrim](https://github.com/adventurewave-labs/cloudtrim) · [live demo](https://cloud-trim-demo.vercel.app/) | 22-rule AWS cost-waste audit & remediation engine — read-only scan, verified fixes, and CUR-reconciled savings reporting demoed against a pinned AWS API emulator |

---

## Published Rust Crates

![Rust projects — animated crate conveyor and GitHub releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/crates.svg?v=4)

[Crate overview](assets/published-crates.svg) · [Downloads on crates.io](https://crates.io/users/marcuspat)

GitHub release tags refer to the source repositories. The crates `secretscan` and `loopgen` come from `secret-scan` and `loopgen-rs`.

### Networking & Observability

| Crate | Purpose |
|---|---|
| [netrain](https://crates.io/crates/netrain) | Matrix-style network packet monitor with IP tracking and threat detection |
| [k8s-netinspect](https://crates.io/crates/k8s-netinspect) | Minimal Kubernetes network inspection — CNI and pod connectivity |

### Security & Cryptography

| Crate | Purpose |
|---|---|
| [cargocrypt](https://crates.io/crates/cargocrypt) | Zero-config cryptographic operations for Rust projects |
| [secretscan](https://crates.io/crates/secretscan) | Blazing-fast secret scanner for codebases -- AWS keys, GitHub tokens, API secrets |

### Utilities

| Crate | Purpose |
|---|---|
| [file-hasher](https://crates.io/crates/file-hasher) | Fast SHA256 / SHA1 / MD5 file hashing CLI with progress output |
| [cargo-forge](https://crates.io/crates/cargo-forge) | Rust project generator -- 7 typed templates for CLI, API server, WebAssembly, game engine, embedded |

### Agent Tooling

| Crate | Purpose |
|---|---|
| [loopgen](https://crates.io/crates/loopgen) | Agentic loops for Claude Code — wizard, TOML configs, bash export, LOOP_STATUS protocol |

---

## Ecosystem Sites

![Seven ecosystem sites with Turbo Flow and Turbo Rig stars](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/sites.svg?v=4)

- [adventurewavelabs.space](https://www.adventurewavelabs.space) — Adventure Wave Labs: the research lab behind Turbo Flow and Turbo Rig, with its labs, initiatives, and repos
- [turboflow.online](https://www.turboflow.online) — Turbo Flow: the developer tool / rules layer for AI-written code (open source, bilingual EN/ES)
- [turbo-rig.com](https://turbo-rig.com) — Turbo Rig: the DevOps tool for AI coding agents — cross-model review gate, fail-closed verdicts, human-held merges
- [agenticplatformengineering.com](https://www.agenticplatformengineering.com) — the practice of running agentic platforms in production: sense-think-act loop, golden paths, agent-native IDP
- [adventureonthewave.com](https://www.adventureonthewave.com) — consulting: paid agentic AI & platform engineering sessions
- [creandotumatrix.com](https://creandotumatrix.com) — LATAM affiliate: AI governance and production operation, en español
- [ancuria.mx](https://ancuria.mx) — the intelligent real-estate network for Puerto Vallarta and Riviera Nayarit: listings, MLS comparison, and city rental market data

---

## Technical Reviews

I've reviewed seven titles for Packt Publishing since 2020, with two print credits. I read manuscripts, test code examples, and send technical feedback to editors.

![Packt — animated review steps and GitHub releases, stars, forks and commits over 90 days](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/reviews.svg?v=4)

[Review process diagram](assets/packt-review-process.svg)

**Latest published title** · [**Claude Beyond the Prompt**](https://www.amazon.com/Claude-Beyond-Prompt-reusable-workflows-ebook/dp/B0H7HXWTLJ) · November 23, 2026

[Full Packt review record](https://www.marcuspatman.space/reviews/)

---

## Read the numbers correctly

| Signal | What it measures | What it does not prove |
|---|---|---|
| Stars | Attention | Installs, retention, or production use |
| Crate downloads | Install events | Unique users — CI runs and reinstalls are counted |
| Recorded demos | A real run of the workload shown | Anything beyond that workload |
| Commits | Default-branch history across contributors | Individual output or usage |

---

## Organizations

![Marcus Patman and both labs with public repository counts](https://raw.githubusercontent.com/marcuspat/marcuspat/profile-graphics/organizations.svg?v=4)

| Org | Focus |
|---|---|
| [adventurewave-labs](https://github.com/adventurewave-labs) | Open-source developer tooling for the Claude and agentic AI ecosystem — the lab behind turbo-flow |
| [creandotumatrix-labs](https://github.com/creandotumatrix-labs) | Agentic AI engineering and cloud-native solutions for Latin America |

---

`Rust` · `Python` · `Shell` · `Kubernetes` · `Terraform` · `ArgoCD` · `AWS` · `GCP` · `Azure` · `Claude Code` · `SPARC`

📧 marcus@adventureonthewave.com · [LinkedIn](https://linkedin.com/in/marcuspatman) · [marcuspatman.space](https://marcuspatman.space) · [X @marcuspat](https://x.com/marcuspat) · [YouTube @marcuspatmanagentics](https://youtube.com/@marcuspatmanagentics)
