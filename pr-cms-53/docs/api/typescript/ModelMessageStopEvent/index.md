Defined in: [src/models/streaming.ts:221](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L221)

Event emitted when the message completes.

## Implements

-   [`ModelMessageStopEventData`](/harness-sdk/pr-cms-53/docs/api/typescript/ModelMessageStopEventData/index.md)

## Constructors

### Constructor

```ts
new ModelMessageStopEvent(data): ModelMessageStopEvent;
```

Defined in: [src/models/streaming.ts:237](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L237)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | [`ModelMessageStopEventData`](/harness-sdk/pr-cms-53/docs/api/typescript/ModelMessageStopEventData/index.md) |

#### Returns

`ModelMessageStopEvent`

## Properties

### type

```ts
readonly type: "modelMessageStopEvent";
```

Defined in: [src/models/streaming.ts:225](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L225)

Discriminator for message stop events.

#### Implementation of

[`ModelMessageStopEventData`](/harness-sdk/pr-cms-53/docs/api/typescript/ModelMessageStopEventData/index.md).[`type`](/harness-sdk/pr-cms-53/docs/api/typescript/ModelMessageStopEventData/index.md#type)

---

### stopReason

```ts
readonly stopReason: StopReason;
```

Defined in: [src/models/streaming.ts:230](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L230)

Reason why generation stopped.

#### Implementation of

[`ModelMessageStopEventData`](/harness-sdk/pr-cms-53/docs/api/typescript/ModelMessageStopEventData/index.md).[`stopReason`](/harness-sdk/pr-cms-53/docs/api/typescript/ModelMessageStopEventData/index.md#stopreason)

---

### additionalModelResponseFields?

```ts
readonly additionalModelResponseFields?: JSONValue;
```

Defined in: [src/models/streaming.ts:235](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L235)

Additional provider-specific response fields.

#### Implementation of

[`ModelMessageStopEventData`](/harness-sdk/pr-cms-53/docs/api/typescript/ModelMessageStopEventData/index.md).[`additionalModelResponseFields`](/harness-sdk/pr-cms-53/docs/api/typescript/ModelMessageStopEventData/index.md#additionalmodelresponsefields)