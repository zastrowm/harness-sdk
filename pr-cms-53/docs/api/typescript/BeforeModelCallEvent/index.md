Defined in: [src/hooks/events.ts:423](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L423)

Event triggered just before the model is invoked. Fired before sending messages to the model for inference.

## Extends

-   [`HookableEvent`](/harness-sdk/pr-cms-53/docs/api/typescript/HookableEvent/index.md)

## Constructors

### Constructor

```ts
new BeforeModelCallEvent(data): BeforeModelCallEvent;
```

Defined in: [src/hooks/events.ts:444](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L444)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | { `agent`: `LocalAgent`; `model`: [`Model`](/harness-sdk/pr-cms-53/docs/api/typescript/Model/index.md); `invocationState`: [`InvocationState`](/harness-sdk/pr-cms-53/docs/api/typescript/InvocationState/index.md); `projectedInputTokens?`: `number`; } & `HookableEventData` |

#### Returns

`BeforeModelCallEvent`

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
readonly type: "beforeModelCallEvent";
```

Defined in: [src/hooks/events.ts:424](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L424)

---

### agent

```ts
readonly agent: LocalAgent;
```

Defined in: [src/hooks/events.ts:425](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L425)

---

### model

```ts
readonly model: Model;
```

Defined in: [src/hooks/events.ts:426](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L426)

---

### invocationState

```ts
readonly invocationState: InvocationState;
```

Defined in: [src/hooks/events.ts:427](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L427)

---

### cancel

```ts
cancel: string | boolean = false;
```

Defined in: [src/hooks/events.ts:434](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L434)

Set by hook callbacks to cancel this model call. When set to `true`, a default cancel message is used. When set to a string, that string is used as the assistant response message.

---

### projectedInputTokens?

```ts
readonly projectedInputTokens?: number;
```

Defined in: [src/hooks/events.ts:442](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L442)

Projected input token count for the upcoming model call. Computed by the agent loop from message metadata and token estimation. Available for hooks and plugins (e.g. conversation managers) to make proactive decisions about context management.

## Methods

### toJSON()

```ts
toJSON(): Pick<BeforeModelCallEvent, "type" | "projectedInputTokens">;
```

Defined in: [src/hooks/events.ts:465](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L465)

Serializes for wire transport, excluding the agent reference and invocationState. Called automatically by JSON.stringify().

#### Returns

`Pick`<`BeforeModelCallEvent`, `"type"` | `"projectedInputTokens"`\>