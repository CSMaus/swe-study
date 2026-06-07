# 25. Multi-Agent Systems & Agentic Workflows

> Hierarchy: `25` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 25.1 Agent Foundations - 25.1.1 Single-Agent Building Blocks
- 25.2 Multi-Agent & Orchestration - 25.2.1 Coordination · 25.2.2 Reliability & Production

---

# 25.1 Agent Foundations

## 25.1.1 Single-Agent Building Blocks

### 25.1.1.1 Agent loop (reason-act-observe)
1. Reason-act-observe loop (ReAct).
2. Agent vs a single LLM call.
3. Termination conditions.
4. Loop control & max steps.
5. Frameworks (LangGraph, AutoGen, CrewAI).

### 25.1.1.2 Tool use & function calling
1. Function/tool-calling mechanics (links to 21.1.2.2).
2. Tool schema/description design.
3. Tool-selection accuracy.
4. Parallel tool calls.
5. Tool errors & retries.
6. Tool-output parsing.

### 25.1.1.3 Memory & state
1. Short-term (context) vs long-term memory.
2. Memory stores - vector/KV (links to 24.7.3.2).
3. State management across steps.
4. Scratchpad / working memory.
5. Memory summarization.

### 25.1.1.4 Planning & task decomposition
1. Plan-and-execute vs reactive.
2. Task decomposition (links to 24.4.2.2).
3. Replanning on failure.
4. Hierarchical planning.
5. Plan verification.

# 25.2 Multi-Agent & Orchestration

## 25.2.1 Coordination

### 25.2.1.1 Multi-agent topologies & roles
1. Single vs multi-agent.
2. Supervisor / orchestrator-worker.
3. Role specialization (planner/coder/critic).
4. Sequential/hierarchical/network topologies.
5. When multi-agent helps vs added overhead.

### 25.2.1.2 Communication protocols & state sharing
1. Message passing between agents.
2. Shared state / blackboard.
3. Protocols (MCP, A2A).
4. Context-window pressure from inter-agent chatter.
5. Structured inter-agent messages.

### 25.2.1.3 Conflict resolution & consensus
1. Conflicting agent outputs.
2. Voting / debate / critique.
3. Consensus mechanisms.
4. Arbiter/judge agent (links to 26).
5. Multi-agent debate quality.

## 25.2.2 Reliability & Production

### 25.2.2.1 Error handling, loops & guardrails
1. Infinite loops / runaway agents.
2. Step/cost budgets.
3. Error recovery & retries.
4. Guardrails on actions (links to 27).
5. Human-in-the-loop checkpoints.
6. Cascading failures.

### 25.2.2.2 Evaluation, cost & observability
1. Agent eval - task success, trajectory quality.
2. Cost explosion from many LLM calls.
3. Tracing agent steps (links to 24.8.3.1).
4. Benchmarks (AgentBench, SWE-bench, tau-bench).
5. Reliability & non-determinism.
