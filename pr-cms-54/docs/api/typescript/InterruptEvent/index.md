Defined in: [src/hooks/events.ts:769](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L769)

Event emitted when an interrupt is raised during agent execution. The `interrupt.source` field discriminates between tool-callback and hook-callback origins. One event fires per unanswered interrupt at the moment the agent stops to wait for responses.

## Extends

-   [`HookableEvent`](/harness-sdk/pr-cms-54/docs/api/typescript/HookableEvent/index.md)

## Constructors

### Constructor

```ts
new InterruptEvent(data): InterruptEvent;
```

Defined in: [src/hooks/events.ts:775](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L775)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | { `agent`: `LocalAgent`; `interrupt`: [`Interrupt`](/harness-sdk/pr-cms-54/docs/api/typescript/Interrupt/index.md); `invocationState`: [`InvocationState`](/harness-sdk/pr-cms-54/docs/api/typescript/InvocationState/index.md); } & `HookableEventData` |

#### Returns

`InterruptEvent`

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
readonly type: "interruptEvent";
```

Defined in: [src/hooks/events.ts:770](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L770)

---

### agent

```ts
readonly agent: LocalAgent;
```

Defined in: [src/hooks/events.ts:771](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L771)

---

### interrupt

```ts
readonly interrupt: Interrupt;
```

Defined in: [src/hooks/events.ts:772](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L772)

---

### invocationState

```ts
readonly invocationState: InvocationState;
```

Defined in: [src/hooks/events.ts:773](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L773)

## Methods

### toJSON()

```ts
toJSON(): Pick<InterruptEvent, "type"> & {
  interrupt: {
     id: string;
     name: string;
     reason?: JSONValue;
     response?: JSONValue;
     source: InterruptSource;
  };
};
```

Defined in: [src/hooks/events.ts:783](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L783)

Serializes for wire transport, excluding agent and invocationState.

#### Returns

`Pick`<`InterruptEvent`, `"type"`\> & { `interrupt`: { `id`: `string`; `name`: `string`; `reason?`: [`JSONValue`](/harness-sdk/pr-cms-54/docs/api/typescript/JSONValue/index.md); `response?`: [`JSONValue`](/harness-sdk/pr-cms-54/docs/api/typescript/JSONValue/index.md); `source`: [`InterruptSource`](/harness-sdk/pr-cms-54/docs/api/typescript/InterruptSource/index.md); }; }