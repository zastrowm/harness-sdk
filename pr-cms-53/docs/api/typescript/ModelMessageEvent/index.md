Defined in: [src/hooks/events.ts:646](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L646)

Event triggered when the model completes a full message. Wraps the assembled message and stop reason after model streaming finishes.

## Extends

-   [`HookableEvent`](/harness-sdk/pr-cms-53/docs/api/typescript/HookableEvent/index.md)

## Constructors

### Constructor

```ts
new ModelMessageEvent(data): ModelMessageEvent;
```

Defined in: [src/hooks/events.ts:653](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L653)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | { `agent`: `LocalAgent`; `message`: [`Message`](/harness-sdk/pr-cms-53/docs/api/typescript/Message/index.md); `stopReason`: [`StopReason`](/harness-sdk/pr-cms-53/docs/api/typescript/StopReason/index.md); `invocationState`: [`InvocationState`](/harness-sdk/pr-cms-53/docs/api/typescript/InvocationState/index.md); } & `HookableEventData` |

#### Returns

`ModelMessageEvent`

#### Overrides

[`HookableEvent`](/harness-sdk/pr-cms-53/docs/api/typescript/HookableEvent/index.md).[`constructor`](/harness-sdk/pr-cms-53/docs/api/typescript/HookableEvent/index.md#constructor)

## Properties

### invocationContext?

```ts
readonly invocationContext?: InvocationContext;
```

Defined in: [src/hooks/events.ts:100](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L100)

The request this event belongs to (`undefined` outside one); pass it to [InvokeOptions.invocationContext](/harness-sdk/pr-cms-53/docs/api/typescript/InvokeOptions/index.md#invocationcontext) to join it.

#### Inherited from

[`HookableEvent`](/harness-sdk/pr-cms-53/docs/api/typescript/HookableEvent/index.md).[`invocationContext`](/harness-sdk/pr-cms-53/docs/api/typescript/HookableEvent/index.md#invocationcontext)

---

### type

```ts
readonly type: "modelMessageEvent";
```

Defined in: [src/hooks/events.ts:647](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L647)

---

### agent

```ts
readonly agent: LocalAgent;
```

Defined in: [src/hooks/events.ts:648](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L648)

---

### message

```ts
readonly message: Message;
```

Defined in: [src/hooks/events.ts:649](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L649)

---

### stopReason

```ts
readonly stopReason: StopReason;
```

Defined in: [src/hooks/events.ts:650](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L650)

---

### invocationState

```ts
readonly invocationState: InvocationState;
```

Defined in: [src/hooks/events.ts:651](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L651)

## Methods

### toJSON()

```ts
toJSON(): Pick<ModelMessageEvent, "type" | "message" | "stopReason">;
```

Defined in: [src/hooks/events.ts:672](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L672)

Serializes for wire transport, excluding the agent reference and invocationState. Called automatically by JSON.stringify().

#### Returns

`Pick`<`ModelMessageEvent`, `"type"` | `"message"` | `"stopReason"`\>