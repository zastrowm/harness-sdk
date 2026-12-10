Defined in: [src/hooks/events.ts:714](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L714)

Event triggered for each streaming progress event from a tool during execution. Wraps a [ToolStreamEvent](/harness-sdk/pr-cms-54/docs/api/typescript/ToolStreamEvent/index.md) with invocation context, keeping the tool authoring interface unchanged — tools construct `ToolStreamEvent` without knowledge of agents or hooks, and the agent layer wraps them at the boundary.

Consistent with [ModelStreamUpdateEvent](/harness-sdk/pr-cms-54/docs/api/typescript/ModelStreamUpdateEvent/index.md) which wraps model streaming events the same way.

## Extends

-   [`HookableEvent`](/harness-sdk/pr-cms-54/docs/api/typescript/HookableEvent/index.md)

## Constructors

### Constructor

```ts
new ToolStreamUpdateEvent(data): ToolStreamUpdateEvent;
```

Defined in: [src/hooks/events.ts:720](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L720)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | { `agent`: `LocalAgent`; `event`: [`ToolStreamEvent`](/harness-sdk/pr-cms-54/docs/api/typescript/ToolStreamEvent/index.md); `invocationState`: [`InvocationState`](/harness-sdk/pr-cms-54/docs/api/typescript/InvocationState/index.md); } & `HookableEventData` |

#### Returns

`ToolStreamUpdateEvent`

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
readonly type: "toolStreamUpdateEvent";
```

Defined in: [src/hooks/events.ts:715](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L715)

---

### agent

```ts
readonly agent: LocalAgent;
```

Defined in: [src/hooks/events.ts:716](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L716)

---

### event

```ts
readonly event: ToolStreamEvent;
```

Defined in: [src/hooks/events.ts:717](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L717)

---

### invocationState

```ts
readonly invocationState: InvocationState;
```

Defined in: [src/hooks/events.ts:718](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L718)

## Methods

### toJSON()

```ts
toJSON(): Pick<ToolStreamUpdateEvent, "type" | "event">;
```

Defined in: [src/hooks/events.ts:733](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L733)

Serializes for wire transport, excluding the agent reference and invocationState. Called automatically by JSON.stringify().

#### Returns

`Pick`<`ToolStreamUpdateEvent`, `"type"` | `"event"`\>