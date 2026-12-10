Defined in: [src/models/streaming.ts:67](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L67)

Event emitted when a new message starts in the stream.

## Implements

-   [`ModelMessageStartEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMessageStartEventData/index.md)

## Constructors

### Constructor

```ts
new ModelMessageStartEvent(data): ModelMessageStartEvent;
```

Defined in: [src/models/streaming.ts:78](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L78)

#### Parameters

| Parameter | Type |
| --- | --- |
| `data` | [`ModelMessageStartEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMessageStartEventData/index.md) |

#### Returns

`ModelMessageStartEvent`

## Properties

### type

```ts
readonly type: "modelMessageStartEvent";
```

Defined in: [src/models/streaming.ts:71](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L71)

Discriminator for message start events.

#### Implementation of

[`ModelMessageStartEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMessageStartEventData/index.md).[`type`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMessageStartEventData/index.md#type)

---

### role

```ts
readonly role: Role;
```

Defined in: [src/models/streaming.ts:76](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/streaming.ts#L76)

The role of the message being started.

#### Implementation of

[`ModelMessageStartEventData`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMessageStartEventData/index.md).[`role`](/harness-sdk/pr-cms-54/docs/api/typescript/ModelMessageStartEventData/index.md#role)