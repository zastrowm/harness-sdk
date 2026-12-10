Defined in: [src/retry/backoff-strategy.ts:126](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/retry/backoff-strategy.ts#L126)

Linear backoff: delay grows as `baseMs * attempt`, capped at `maxMs`, then jittered.

## Implements

-   [`BackoffStrategy`](/harness-sdk/pr-cms-54/docs/api/typescript/BackoffStrategy/index.md)

## Constructors

### Constructor

```ts
new LinearBackoff(opts?): LinearBackoff;
```

Defined in: [src/retry/backoff-strategy.ts:136](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/retry/backoff-strategy.ts#L136)

#### Parameters

| Parameter | Type | Description |
| --- | --- | --- |
| `opts?` | [`LinearBackoffOptions`](/harness-sdk/pr-cms-54/docs/api/typescript/LinearBackoffOptions/index.md) | Delay configuration. |

#### Returns

`LinearBackoff`

#### Throws

Error when `jitter` is not a supported mode, `baseMs` is negative or not finite, or `maxMs` is negative or NaN.

## Methods

### nextDelay()

```ts
nextDelay(ctx): number;
```

Defined in: [src/retry/backoff-strategy.ts:149](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/retry/backoff-strategy.ts#L149)

Returns the delay in milliseconds before the next attempt.

Must be a non-negative finite number. Implementations should treat `ctx.attempt < 1` as a programmer error.

#### Parameters

| Parameter | Type |
| --- | --- |
| `ctx` | [`BackoffContext`](/harness-sdk/pr-cms-54/docs/api/typescript/BackoffContext/index.md) |

#### Returns

`number`

#### Implementation of

[`BackoffStrategy`](/harness-sdk/pr-cms-54/docs/api/typescript/BackoffStrategy/index.md).[`nextDelay`](/harness-sdk/pr-cms-54/docs/api/typescript/BackoffStrategy/index.md#nextdelay)