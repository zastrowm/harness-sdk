Defined in: [src/models/model.ts:387](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L387)

Options for counting tokens in a set of messages.

## Properties

### systemPrompt?

```ts
systemPrompt?: SystemPrompt;
```

Defined in: [src/models/model.ts:392](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L392)

System prompt to guide the model’s behavior. Can be a simple string or an array of content blocks for advanced caching.

---

### toolSpecs?

```ts
toolSpecs?: ToolSpec[];
```

Defined in: [src/models/model.ts:397](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L397)

Array of tool specifications to include in the count.