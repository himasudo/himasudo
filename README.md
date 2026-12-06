<p>
  <picture>
    <source media="(max-width: 560px)" srcset="assets/hero/cover-compact.svg">
    <img src="assets/hero/cover.svg" alt="Himanshu Kandpal" width="960">
  </picture>
</p>

## Backend & AI engineer

I build Python backends for AI products. My work includes a retrieval-augmented support agent and a skills-gap scoring engine for career assessment. My current stack is **FastAPI, PostgreSQL, and Redis**.

Open to software development, backend, and AI engineering roles.\
[LinkedIn](https://www.linkedin.com/in/himasudo/) · [Selected projects](#selected-projects)

## Selected projects

### [Loopn](https://github.com/himasudo/loopn)

A self-hosted control plane for Claude Code and Codex. Loopn verifies changes in a separate workspace before opening pull requests and can require hidden acceptance tests. It persists execution stages in SQLite and reconciles interrupted GitHub operations on restart.

<p>
  <picture>
    <source media="(max-width: 990px)" srcset="assets/projects/loopn-compact.svg">
    <img src="assets/projects/loopn.svg" alt="Loopn workflow from planning and agent execution through verification and pull request creation." width="960">
  </picture>
</p>

[Merged Claude Code demo PR](https://github.com/himasudo/loopn-demo/pull/2)

### [kvstore](https://github.com/himasudo/kvstore)

A concurrent C++23 key-value server for Linux with a RESP command interface and per-worker `epoll` loops. It serializes mutations through a write-ahead log and calls `fsync` before updating memory and acknowledging each write. Recovery loads a snapshot and replays the log in mutation order.

<p>
  <picture>
    <source media="(max-width: 990px)" srcset="assets/projects/kvstore-compact.svg">
    <img src="assets/projects/kvstore.svg" alt="Durable write order in kvstore. Append to the log, fsync it, apply the mutation in memory, then reply." width="960">
  </picture>
</p>

### [Memory Systems Lab](https://github.com/himasudo/memory-system-interactive)

An interactive course that traces `hist[data[i]]++` through CPU execution, virtual address translation, caches, and DRAM. The simulations let you step through page-table walks, cache replacement, and cache coherence.

<p>
  <picture>
    <source media="(max-width: 990px)" srcset="assets/projects/memory-compact.svg">
    <img src="assets/projects/memory.svg" alt="A simplified path from C source through a CPU cache to DRAM on a cache miss." width="960">
  </picture>
</p>

[Open the lab](https://himasudo.github.io/memory-system-interactive/)

## Experience

**Backend Consultant (contract), Northcorp Software · 2026**\
Built a skills-gap engine that combines weighted scoring with a graph of job roles to assess how well a résumé matches a job description. Contributed to the platform’s FastAPI and PostgreSQL backend architecture.

**Associate AI Engineer, Novagito AI · 2024–2025**\
Built Qdrant-backed retrieval across PDF, XLSX, CSV, and text sources for a multichannel support agent. Developed messaging integrations and analytics APIs in Django REST Framework.
