Defined in: [src/hooks/events.ts:511](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L511)

Event triggered after the model invocation completes. Fired after the model finishes generating a response, whether successful or failed. Uses reverse callback ordering for proper cleanup semantics.

Note: stopData may be undefined if an error occurs before the model completes.

## Extends

-   [`HookableEvent`](/harness-sdk/pr-cms-54/docs/api/typescript/HookableEvent/index.md)

## Constructors

### Constructor

```ts
new AfterModelCallEvent(data): AfterModelCallEvent;
```

Defined in: [src/hooks/events.ts:536](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L536)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | { `agent`: `LocalAgent`; `model`: [`Model`](/harness-sdk/pr-cms-54/docs/api/typescript/Model/index.md); `invocationState`: [`InvocationState`](/harness-sdk/pr-cms-54/docs/api/typescript/InvocationState/index.md); `attemptCount`: `number`; `stopData?`: [`ModelStopResponse`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelStopResponse/index.md); `error?`: `Error`; } & `HookableEventData` |

#### Returns

`AfterModelCallEvent`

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
readonly type: "afterModelCallEvent";
```

Defined in: [src/hooks/events.ts:512](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L512)

---

### agent

```ts
readonly agent: LocalAgent;
```

Defined in: [src/hooks/events.ts:513](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L513)

---

### model

```ts
readonly model: Model;
```

Defined in: [src/hooks/events.ts:514](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L514)

---

### stopData?

```ts
readonly stopData?: ModelStopResponse;
```

Defined in: [src/hooks/events.ts:515](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L515)

---

### error?

```ts
readonly error?: Error;
```

Defined in: [src/hooks/events.ts:516](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L516)

---

### invocationState

```ts
readonly invocationState: InvocationState;
```

Defined in: [src/hooks/events.ts:517](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L517)

---

### attemptCount

```ts
readonly attemptCount: number;
```

Defined in: [src/hooks/events.ts:528](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L528)

1-indexed count of model attempts for this turn, including the attempt that just completed (or failed). The first call in a turn is `1`; each subsequent retry increments by one.

Retry strategies may rely on `attemptCount === 1` to mark the start of a new retry sequence (e.g. to clear per-turn state carried over from a previous turn). The agent loop guarantees this marker on every fresh turn.

---

### retry?

```ts
retry?: boolean;
```

Defined in: [src/hooks/events.ts:534](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L534)

Optional flag that can be set by hook callbacks to request a retry of the model call. When set to true, the agent will retry the model invocation.

## Methods

### toJSON()

```ts
toJSON(): Pick<AfterModelCallEvent, "type" | "stopData" | "attemptCount"> & {
  error?: {
     message?: string;
  };
};
```

Defined in: [src/hooks/events.ts:568](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L568)

Serializes for wire transport, excluding the agent reference, invocationState, and mutable retry flag. Converts Error to an extensible object for safe wire serialization. Called automatically by JSON.stringify().

#### Returns

`Pick`<`AfterModelCallEvent`, `"type"` | `"stopData"` | `"attemptCount"`\> & { `error?`: { `message?`: `string`; }; }