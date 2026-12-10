Defined in: [src/models/model.ts:403](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L403)

Options for [Model.summarize](/harness-sdk/pr-cms-54/docs/api/typescript/Model/index.md#summarize).

## Properties

### systemPrompt?

```ts
systemPrompt?: SystemPrompt;
```

Defined in: [src/models/model.ts:407](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L407)

The request’s system prompt.

---

### toolSpecs?

```ts
toolSpecs?: ToolSpec[];
```

Defined in: [src/models/model.ts:412](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L412)

The request’s tool specifications.

---

### instructions?

```ts
instructions?: string;
```

Defined in: [src/models/model.ts:418](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L418)

Summarization instructions replacing the default ones, which `undefined` or `''` keeps. The base implementation’s instruction not to act on the request or call tools is always sent.

---

### cancelSignal?

```ts
cancelSignal?: AbortSignal;
```

Defined in: [src/models/model.ts:423](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L423)

Signal that aborts the call.

---

### agentMetadata?

```ts
agentMetadata?: AgentMetadata;
```

Defined in: [src/models/model.ts:429](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L429)

Metadata of the invoking agent, as passed to `stream()`. A provider may consult it to derive a prompt-cache routing key, so a replay can share the agent’s cache.