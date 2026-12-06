<p>
  <picture>
    <source media="(max-width: 560px)" srcset="assets/hero/cover-compact.svg">
    <img src="assets/hero/cover.svg" alt="Himanshu Kandpal" width="960">
  </picture>
</p>

## Backend & AI engineer

I build Python APIs, background jobs, and AI applications. My current stack is **FastAPI, PostgreSQL, and Redis**. I study Linux networking and I/O through C and C++ projects, and I’m learning how distributed systems recover from failures.

Open to software development, backend, and AI engineering roles.\
[LinkedIn](https://www.linkedin.com/in/himasudo/) · [Selected projects](#selected-projects)

## Selected projects

### [Loopn](https://github.com/himasudo/loopn)

A self-hosted control plane for coding agents. Agents work in isolated workspaces, and Loopn verifies their changes before opening pull requests. It records progress in SQLite so it can resume after an interruption.

<p>
  <picture>
    <source media="(max-width: 990px)" srcset="assets/projects/loopn-compact.svg">
    <img src="assets/projects/loopn.svg" alt="Loopn workflow from planning and agent execution through verification and pull request creation." width="960">
  </picture>
</p>

[See a Claude Code pull request that passed CI](https://github.com/himasudo/loopn-demo/pull/2)

### [kvstore](https://github.com/himasudo/kvstore)

A concurrent C++23 key-value server for Linux with a RESP command interface and per-worker `epoll` loops. It syncs each mutation to a write-ahead log before updating memory and replying. On restart, it loads a snapshot and replays the log.

<p>
  <picture>
    <source media="(max-width: 990px)" srcset="assets/projects/kvstore-compact.svg">
    <img src="assets/projects/kvstore.svg" alt="Durable write order in kvstore. Append to the log, fsync it, apply the mutation in memory, then reply." width="960">
  </picture>
</p>

### [Memory Systems Lab](https://github.com/himasudo/memory-system-interactive)

An interactive course that follows `hist[data[i]]++` through CPU execution, address translation, caches, and DRAM. The labs let you step through the example machine and see how its state changes.

<p>
  <picture>
    <source media="(max-width: 990px)" srcset="assets/projects/memory-compact.svg">
    <img src="assets/projects/memory.svg" alt="A simplified path from C source through a CPU cache to DRAM on a cache miss." width="960">
  </picture>
</p>

[Open the lab](https://himasudo.github.io/memory-system-interactive/)

## Experience

**Backend Consultant (contract), Northcorp Software · 2026**\
Built a skills-gap analysis engine and contributed to the FastAPI and PostgreSQL backend for a career-assessment platform.

**Associate AI Engineer, Novagito AI · 2024–2025**\
Built document retrieval for customer-support chat with Qdrant and hosted LLMs. Developed Django REST Framework APIs and ran background jobs with Celery and Redis.
