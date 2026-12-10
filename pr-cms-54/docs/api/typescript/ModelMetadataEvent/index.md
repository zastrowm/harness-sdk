Defined in: [src/models/streaming.ts:274](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L274)

Event containing metadata about the stream. Includes usage statistics, performance metrics, and trace information.

## Implements

-   [`ModelMetadataEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md)

## Constructors

### Constructor

```ts
new ModelMetadataEvent(data): ModelMetadataEvent;
```

Defined in: [src/models/streaming.ts:295](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L295)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | [`ModelMetadataEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md) |

#### Returns

`ModelMetadataEvent`

## Properties

### type

```ts
readonly type: "modelMetadataEvent";
```

Defined in: [src/models/streaming.ts:278](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L278)

Discriminator for metadata events.

#### Implementation of

[`ModelMetadataEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md).[`type`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md#type)

---

### usage?

```ts
readonly usage?: Usage;
```

Defined in: [src/models/streaming.ts:283](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L283)

Token usage information.

#### Implementation of

[`ModelMetadataEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md).[`usage`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md#usage)

---

### metrics?

```ts
readonly metrics?: Metrics;
```

Defined in: [src/models/streaming.ts:288](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L288)

Performance metrics.

#### Implementation of

[`ModelMetadataEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md).[`metrics`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md#metrics)

---

### trace?

```ts
readonly trace?: unknown;
```

Defined in: [src/models/streaming.ts:293](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L293)

Trace information for observability.

#### Implementation of

[`ModelMetadataEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md).[`trace`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMetadataEventData/index.md#trace)