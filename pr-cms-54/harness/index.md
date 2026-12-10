# Strands harness

Run with benchmarked defaults. Tune tools, context, and memory.

## Run your first agent

Create a working agent with one import. The harness has a system prompt, shell and file tools, and web access already configured.

### Python

```sh
pip install strands-harness
```

```python
from strands_harness import create_harness

agent = create_harness()
agent("Summarize what this repository does.")
```

### TypeScript

```sh
npm install @strands-agents/harness
```

```typescript
import { createHarness } from '@strands-agents/harness'

const agent = await createHarness()
await agent.invoke('Summarize what this repository does.')
```

### Rust

```sh
cargo add strands-harness strands && cargo add tokio --features macros,rt-multi-thread
```

```rust
use strands_harness::{HarnessAgentOptions, create_harness};

#[tokio::main]
async fn main() -> strands::Result<()> {
    let mut agent = create_harness(HarnessAgentOptions::default()).await?;
    agent.invoke("Summarize what this repository does.").await?;
    agent.shutdown().await
}
```

## Capabilities

- **Work with files and the web.** Read and edit files, run shell commands, and use web access to research a task. [Explore built-in tools](http://github.programdotrun.com/harness-sdk/pr-cms-54/docs/user-guide/harness/tools/shell-and-files/).
- **Manage long-running context.** Move bulky tool results out of the context window and cache parts of requests that repeat. [Explore context management](http://github.programdotrun.com/harness-sdk/pr-cms-54/docs/user-guide/harness/configure/context-and-caching/).
- **Resume work across runs.** Resume a conversation by session ID. The agent uses long-term memory to recall facts across conversations. [Explore sessions](http://github.programdotrun.com/harness-sdk/pr-cms-54/docs/user-guide/harness/configure/sessions/).

## Content

- [The Strands Harness and Harness SDK now support Rust](http://github.programdotrun.com/harness-sdk/pr-cms-54/blog/strands-agents-rust-harness-sdk/) (Strands Blog, November 30, 2026): The Strands Harness and Harness SDK are now available in Rust as a v0.1.0 developer preview. We built them with Strands Factory, which we're also open sourcing this week.
- [Strands Factory: how we build software with autonomous agents](http://github.programdotrun.com/harness-sdk/pr-cms-54/blog/introducing-strands-factory/) (Strands Blog, November 30, 2026): Strands Factory is an open source software factory built on Strands. It triages and reproduces issues, turns them into tested pull requests, reviews changes and keeps a codebase healthy on a schedule, working on its own for hours at a time. You can reach it from GitHub, Slack, its web app on desktop or phone, your terminal and your editor. The Strands team uses it for much of its day-to-day engineering. It built the Strands Harness and Harness SDK in Rust.
- [From 60% to 99% task success: Introducing harness optimization in Strands Evals](http://github.programdotrun.com/harness-sdk/pr-cms-54/blog/introducing-harness-optimization-strands-evals/) (Strands Blog, November 30, 2026): Harness optimization tunes your agent's prompts, tool descriptions, skills and settings against your own tasks. On τ²-bench telecom it raised Claude Haiku 5.5's task success rate from 60% to 99% and cut its token cost per task by 16%.

## Start with Strands harness

- [Run the quickstart](http://github.programdotrun.com/harness-sdk/pr-cms-54/docs/user-guide/harness/quickstart/)
- [Configure the harness](http://github.programdotrun.com/harness-sdk/pr-cms-54/docs/user-guide/harness/reference/configuration/)
- [Explore the Harness SDK](http://github.programdotrun.com/harness-sdk/pr-cms-54/harness-sdk/)
