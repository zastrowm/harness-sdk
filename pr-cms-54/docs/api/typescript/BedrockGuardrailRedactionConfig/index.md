Defined in: [src/models/bedrock.ts:270](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L270)

Redaction configuration for Bedrock guardrails. Controls whether and how blocked content is replaced.

## Properties

### input?

```ts
input?: boolean;
```

Defined in: [src/models/bedrock.ts:272](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L272)

Redact input when blocked.

#### Default Value

```ts
true
```

---

### inputMessage?

```ts
inputMessage?: string;
```

Defined in: [src/models/bedrock.ts:275](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L275)

Replacement message for redacted input.

#### Default Value

```ts
'[User input redacted.]'
```

---

### output?

```ts
output?: boolean;
```

Defined in: [src/models/bedrock.ts:278](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L278)

Redact output when blocked.

#### Default Value

```ts
false
```

---

### outputMessage?

```ts
outputMessage?: string;
```

Defined in: [src/models/bedrock.ts:281](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L281)

Replacement message for redacted output.

#### Default Value

```ts
'[Assistant output redacted.]'
```