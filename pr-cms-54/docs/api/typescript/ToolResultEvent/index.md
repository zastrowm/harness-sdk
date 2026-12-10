Defined in: [src/hooks/events.ts:681](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L681)

Event triggered when a tool execution completes. Wraps the tool result block after a tool finishes execution.

## Extends

-   [`HookableEvent`](/harness-sdk/pr-cms-54/docs/api/typescript/HookableEvent/index.md)

## Constructors

### Constructor

```ts
new ToolResultEvent(data): ToolResultEvent;
```

Defined in: [src/hooks/events.ts:687](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L687)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | { `agent`: `LocalAgent`; `result`: [`ToolResultBlock`](/harness-sdk/pr-cms-54/docs/api/typescript/ToolResultBlock/index.md); `invocationState`: [`InvocationState`](/harness-sdk/pr-cms-54/docs/api/typescript/InvocationState/index.md); } & `HookableEventData` |

#### Returns

`ToolResultEvent`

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
readonly type: "toolResultEvent";
```

Defined in: [src/hooks/events.ts:682](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L682)

---

### agent

```ts
readonly agent: LocalAgent;
```

Defined in: [src/hooks/events.ts:683](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L683)

---

### result

```ts
readonly result: ToolResultBlock;
```

Defined in: [src/hooks/events.ts:684](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L684)

---

### invocationState

```ts
readonly invocationState: InvocationState;
```

Defined in: [src/hooks/events.ts:685](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L685)

## Methods

### toJSON()

```ts
toJSON(): Pick<ToolResultEvent, "type" | "result">;
```

Defined in: [src/hooks/events.ts:700](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L700)

Serializes for wire transport, excluding the agent reference and invocationState. Called automatically by JSON.stringify().

#### Returns

`Pick`<`ToolResultEvent`, `"type"` | `"result"`\>