Defined in: [src/hooks/events.ts:742](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L742)

Event triggered as the final event in the agent stream. Wraps the agent result containing the stop reason and last message.

## Extends

-   [`HookableEvent`](/harness-sdk/pr-cms-54/docs/api/typescript/HookableEvent/index.md)

## Constructors

### Constructor

```ts
new AgentResultEvent(data): AgentResultEvent;
```

Defined in: [src/hooks/events.ts:748](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L748)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | { `agent`: `LocalAgent`; `result`: [`AgentResult`](/harness-sdk/pr-cms-54/docs/api/typescript/AgentResult/index.md); `invocationState`: [`InvocationState`](/harness-sdk/pr-cms-54/docs/api/typescript/InvocationState/index.md); } & `HookableEventData` |

#### Returns

`AgentResultEvent`

#### Overrides

[`HookableEvent`](/harness-sdk/pr-cms-54/docs/api/typescript/HookableEvent/index.md).[`constructor`](/harness-sdk/pr-cms-54/docs/api/typescript/HookableEvent/index.md#constructor)

## Properties

### invocationContext?

```ts
readonly invocationContext?: InvocationContext;
```

Defined in: [src/hooks/events.ts:100](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L100)

The request this event belongs to (`undefined` outside one); pass it to [InvokeOptions.invocationContext](/harness-sdk/pr-cms-54/docs/api/typescript/InvokeOptions/index.md#invocationcontext) to join it.

#### Inherited from

[`HookableEvent`](/harness-sdk/pr-cms-54/docs/api/typescript/HookableEvent/index.md).[`invocationContext`](/harness-sdk/pr-cms-54/docs/api/typescript/HookableEvent/index.md#invocationcontext)

---

### type

```ts
readonly type: "agentResultEvent";
```

Defined in: [src/hooks/events.ts:743](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L743)

---

### agent

```ts
readonly agent: LocalAgent;
```

Defined in: [src/hooks/events.ts:744](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L744)

---

### result

```ts
readonly result: AgentResult;
```

Defined in: [src/hooks/events.ts:745](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L745)

---

### invocationState

```ts
readonly invocationState: InvocationState;
```

Defined in: [src/hooks/events.ts:746](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L746)

## Methods

### toJSON()

```ts
toJSON(): Pick<AgentResultEvent, "type" | "result">;
```

Defined in: [src/hooks/events.ts:759](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L759)

Serializes for wire transport, excluding the agent reference and invocationState. Called automatically by JSON.stringify().

#### Returns

`Pick`<`AgentResultEvent`, `"type"` | `"result"`\>