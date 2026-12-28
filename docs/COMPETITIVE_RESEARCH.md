# zeigarnik — Competitive Research

## Executive Summary

Tools addressing open loops, procrastination, and context-switch recovery fall into **personal GTD task managers** (**Todoist**, **Things 3**, **Sunsama**) and **distributed background task queues** (**Celery**).

While task apps store long-term lists in cloud UIs, none of them provide a **zero-dependency, deterministic Python library, CLI, and stdio MCP server** that generates **2-minute inertia starters**, decomposes **Arrhenius activation barriers**, scores **Phoenix salvage candidates**, and captures **SHA-digested working-memory scent trails**. `zeigarnik` (`v0.1.2`) fills that lightweight developer-local niche.

## Key Research Findings

1. **Attention Residue Degrades Post-Switch Performance**: Sophie Leroy (*Organizational Behavior and Human Decision Processes*, 2009) established that unfinished tasks leave "attention residue" in working memory when switching to a new task—and that writing an explicit "ready-to-resume" plan helps disengage cleanly (https://doi.org/10.1016/j.obhdp.2009.04.002).
2. **Interruptions Cost ~23 Minutes of Recovery Time**: Gloria Mark et al. (*CHI 2008*, *"The Cost of Interrupted Work: More Speed and Stress"*) showed knowledge workers compensate for interruptions with higher stress and time pressure, taking ~23 minutes to return to a primary task (https://dl.acm.org/doi/10.1145/1357054.1357072).
3. **Only 10% of Interrupted Developers Resume Coding Within 1 Minute**: Parnin & Rugaber (*Software Quality Journal*, 2011) analyzed over 10,000 programming sessions from 86 developers, finding only 10% resumed within a minute and only 7% went straight to editing without searching to rebuild context (https://doi.org/10.1007/s11219-010-9104-9).
4. **Bluma Zeigarnik's Effect Drives Open-Loop Friction**: Uncompleted tasks remain persistently active in prospective memory (Dodhia & Dismukes, 2005), causing both procrastination and mental fatigue until externalized.
5. **Commercial GTD Apps Focus on Cloud Capture & Daily Rituals**: **Todoist** prioritizes rapid NLP capture, **Things 3** prioritizes aesthetic Apple-ecosystem GTD lists, and **Sunsama** guides realistic daily scoping (https://todoist.com/, https://culturedcode.com/things/, https://www.sunsama.com/).
6. **Celery Solves a Totally Different Problem**: Distributed task queues execute asynchronous worker jobs across brokers—unrelated to human working-memory offloading or context reload.

## Competitor Profiles

### 1. Todoist
- **Category**: Commercial cross-platform task manager (https://todoist.com/).
- **Strengths**: Fast natural-language capture, reminders, recurring tasks, labels, and integrations across web, desktop, and mobile.
- **Limitations**: Infinite backlogs can worsen open-loop guilt; lacks Arrhenius barrier modeling, Phoenix salvage scoring, and SHA-digested scent trails.

### 2. Things 3 (Cultured Code)
- **Category**: Commercial Apple-ecosystem GTD task manager (https://culturedcode.com/things/).
- **Strengths**: Clean GTD buckets (`Inbox`, `Today`, `Upcoming`, `Anytime`, `Someday`), checklists, and Evening Review reduce visual overwhelm.
- **Limitations**: Apple-only proprietary app; no headless Python SDK, CLI, or stdio MCP server.

### 3. Sunsama
- **Category**: Commercial guided daily planner (https://www.sunsama.com/).
- **Strengths**: Pulls tasks from Jira/Todoist/Gmail/Calendar into realistic daily startup/shutdown rituals with timeboxing.
- **Limitations**: Subscription cloud service; no deterministic scent-trail digesting or Phoenix prototype salvage scoring.

### 4. Celery
- **Category**: Open-source distributed task queue for Python (https://docs.celeryq.dev/).
- **Strengths**: Reliable asynchronous job execution, retries, and scheduling across Redis/RabbitMQ brokers.
- **Limitations**: Built for *machine* background jobs, not human task initiation or cognitive offloading.

### 5. Plain Markdown / Scratchpads
- **Category**: Unstructured local text notes.
- **Strengths**: Zero lock-in, instant typing, works in any editor.
- **Limitations**: No structured `trail_digest`, urgency-sorted `OffloadReport`, or deterministic 2-minute micro-starter generation.

## Multi-Dimensional Comparison Matrix

| Dimension | `zeigarnik` | Todoist | Things 3 | Sunsama | Celery |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Primary Job** | Initiation, salvage & scent trails | Fast GTD capture | Apple GTD lists | Daily guided plan | Async job queue |
| **2-Min Inertia Starter** | Built-in (`engine.py`) | Manual | Manual | Guided ritual | N/A |
| **Arrhenius Barrier Catalyst** | Built-in | No | No | No | N/A |
| **Phoenix Salvage Scoring** | Built-in | No | No | No | N/A |
| **Working-Memory Scent Trail** | SHA-digested | No | No | No | N/A |
| **Open-Loop Offloading** | Built-in (`OffloadReport`) | Cloud inbox | GTD buckets | Daily container | Broker queue |
| **Cross-Device Mobile Sync** | No (stateless) | Yes | Apple sync | Yes | N/A |
| **Runtime Dependencies** | `0` (pure stdlib) | Cloud app | Apple app | Cloud app | Broker + worker |
| **Stdio MCP Server** | Built-in (`zeigarnik-mcp`) | Plugin | None | None | None |
| **Offline / Zero Egress** | Yes (100% local) | No (cloud) | Local + sync | No (cloud) | Self-hosted |
| **License / Cost** | MIT (free) | Freemium / Paid | One-time paid | Subscription | BSD-3-Clause |

## Architectural Differentiators

- **Research-Grounded Context Reload**: Directly implements Leroy's "ready-to-resume" closure ritual as a deterministic, SHA-digested `ScentTrail`.
- **Prototype Salvage Math**: `score_phoenix_salvage()` objectively ranks dormant prototypes by reusability, strategic fit, and age.
- **Zero-Dependency Local Execution**: Pure Python 3.11+ stdlib with native `zeigarnik-mcp` stdio support.

## When Competitors Are Strictly Superior

- Choose **Todoist** for **cross-platform mobile capture, reminders, and team task sharing**.
- Choose **Things 3** for a **polished Apple-ecosystem personal GTD app**.
- Choose **Sunsama** for **guided daily startup/shutdown rituals** aggregating Jira, Gmail, and Calendar.
- Choose **Celery** for **distributed asynchronous machine job execution**.

## Evaluation Methodology

Each tool was evaluated on documented upstream capabilities: task-initiation starters, barrier modeling, prototype salvage, scent trails, open-loop offloading, mobile sync, and runtime footprint. No synthetic latency benchmarks against external platforms are claimed.

## Deep-Dive Trade-Offs: Local Momentum vs. Cloud Lists

1. **Closing Open Loops vs. Accumulating Backlogs**: `zeigarnik` focuses on statelessly lowering activation energy and recording scent trails before switching away.
2. **Developer Automation vs. Mobile UX**: Zero-dep Python + MCP integrates directly into coding agents; mobile apps excel at on-the-go capture.

## Maintenance & Update Cadence

- **Quarterly**: Re-verify upstream links and features for Todoist, Things 3, Sunsama, and Celery.
- **Per Release**: Re-run `pytest -q --repos zeigarnik` alongside `pytest -q`.

## Frequently Asked Questions (FAQ)

**Q: Can `zeigarnik` replace Celery for background jobs?**
No. It is a stateless cognitive-momentum and context-reload utility, not a distributed queue.

**Q: Can `zeigarnik` sync tasks across my phone and laptop?**
No. It operates statelessly via Python API, CLI, and MCP without cloud sync.

## Summary Recommendation

- **Task Initiation, Salvage & Scent Trails**: Adopt `zeigarnik` (`pip install -e .`).
- **Long-Term Personal Lists & Daily Planning**: Pair with **Todoist**, **Things 3**, or **Sunsama**.

## Glossary

- **Attention Residue**: Lingering cognitive load from an unfinished prior task (Leroy, 2009).
- **Prospective Memory**: Memory for future intentions interrupted mid-flight (Dodhia & Dismukes, 2005).
- **Scent Trail**: Minimal `(file_path, symbol, next_step)` digest enabling rapid context reload.

## Sources & References

1. Leroy (2009) — *Why is it so hard to do my work? The challenge of attention residue*: https://doi.org/10.1016/j.obhdp.2009.04.002
2. Mark, Gudith & Klocke (CHI 2008) — *The Cost of Interrupted Work*: https://dl.acm.org/doi/10.1145/1357054.1357072
3. Parnin & Rugaber (2011) — *Resumption Strategies for Interrupted Programming Tasks*: https://doi.org/10.1007/s11219-010-9104-9
4. Todoist: https://todoist.com/
5. Things 3 (Cultured Code): https://culturedcode.com/things/
6. Sunsama: https://www.sunsama.com/
7. Celery Distributed Task Queue: https://docs.celeryq.dev/

*Maintained in `skupriienko/zeigarnik` under MIT.*

## Additional Research Context

- **Ready-to-Resume Plans**: Leroy & Glomb demonstrated that brief explicit transition notes measurably reduce attention residue on task switches.
- **Code Navigation Overhead**: Parnin & Rugaber showed developers spend significant recovery time searching across files after interruptions.
- **Zero-Telemetry Offloading**: Externalizing open loops locally removes cognitive load without introducing cloud notification clutter.

## Summary Verdict

- **Cross-Device Task Management**: Use **Todoist**, **Things 3**, or **Sunsama**.
- **Distributed Job Queues**: Use **Celery**.
- **Developer-Local Initiation, Salvage & Scent Trails**: Use **`zeigarnik`**.

*Last verified against upstream documentation in 2026.*
