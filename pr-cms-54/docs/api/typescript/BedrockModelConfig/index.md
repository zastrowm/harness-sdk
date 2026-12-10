Defined in: [src/models/bedrock.ts:368](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L368)

Configuration interface for AWS Bedrock model provider.

Extends BaseModelConfig with Bedrock-specific configuration options for model parameters, caching, and additional request/response fields.

## Example

```typescript
const config: BedrockModelConfig = {
  modelId: 'global.anthropic.claude-sonnet-4-6',
  maxTokens: 1024,
  temperature: 0.7,
  cacheConfig: { strategy: 'auto' }
}
```

## Extends

-   [`BaseModelConfig`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md)

## Extended by

-   [`BedrockModelOptions`](/harness-sdk/pr-cms-54/docs/api/typescript/BedrockModelOptions/index.md)

## Properties

### maxTokens?

```ts
maxTokens?: number;
```

Defined in: [src/models/bedrock.ts:376](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L376)

Maximum number of tokens to generate in the response.

#### Default Value

the model’s `maxOutputTokens` from the model info when known; otherwise `maxTokens` is not sent and Bedrock’s per-model default applies.

#### See

[https://docs.aws.amazon.com/bedrock/latest/APIReference/API\_runtime\_InferenceConfiguration.html](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InferenceConfiguration.html)

#### Overrides

[`BaseModelConfig`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md).[`maxTokens`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md#maxtokens)

---

### temperature?

```ts
temperature?: number;
```

Defined in: [src/models/bedrock.ts:383](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L383)

Controls randomness in generation.

#### See

[https://docs.aws.amazon.com/bedrock/latest/APIReference/API\_runtime\_InferenceConfiguration.html](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InferenceConfiguration.html)

#### Overrides

[`BaseModelConfig`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md).[`temperature`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md#temperature)

---

### topP?

```ts
topP?: number;
```

Defined in: [src/models/bedrock.ts:390](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L390)

Controls diversity via nucleus sampling.

#### See

[https://docs.aws.amazon.com/bedrock/latest/APIReference/API\_runtime\_InferenceConfiguration.html](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InferenceConfiguration.html)

#### Overrides

[`BaseModelConfig`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md).[`topP`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md#topp)

---

### stopSequences?

```ts
stopSequences?: string[];
```

Defined in: [src/models/bedrock.ts:395](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L395)

Array of sequences that will stop generation when encountered.

---

### cacheConfig?

```ts
cacheConfig?: CacheConfig;
```

Defined in: [src/models/bedrock.ts:402](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L402)

Configuration for prompt caching.

#### See

[https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html)

---

### additionalRequestFields?

```ts
additionalRequestFields?: JSONValue;
```

Defined in: [src/models/bedrock.ts:407](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L407)

Additional fields to include in the Bedrock request.

---

### additionalResponseFieldPaths?

```ts
additionalResponseFieldPaths?: string[];
```

Defined in: [src/models/bedrock.ts:412](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L412)

Additional response field paths to extract from the Bedrock response.

---

### additionalArgs?

```ts
additionalArgs?: JSONValue;
```

Defined in: [src/models/bedrock.ts:419](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L419)

Additional arguments to pass through to the Bedrock Converse API. Spread over the built request; an `inferenceConfig` here is merged per key over the one built from the typed options, so the caller’s keys win.

#### See

[https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/bedrock-runtime/command/ConverseStreamCommand/](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/bedrock-runtime/command/ConverseStreamCommand/)

---

### stream?

```ts
stream?: boolean;
```

Defined in: [src/models/bedrock.ts:429](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L429)

Whether or not to stream responses from the model.

This will use the ConverseStream API instead of the Converse API.

#### See

-   [https://docs.aws.amazon.com/bedrock/latest/APIReference/API\_runtime\_Converse.html](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html)
-   [https://docs.aws.amazon.com/bedrock/latest/APIReference/API\_runtime\_ConverseStream.html](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html)

---

### includeToolResultStatus?

```ts
includeToolResultStatus?: boolean | "auto";
```

Defined in: [src/models/bedrock.ts:437](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L437)

Flag to include status field in tool results.

-   `true`: Always include status field
-   `false`: Never include status field
-   `'auto'`: Automatically determine based on model ID (default)

---

### guardrailConfig?

```ts
guardrailConfig?: BedrockGuardrailConfig;
```

Defined in: [src/models/bedrock.ts:443](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L443)

Guardrail configuration for content filtering and safety controls.

#### See

[https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)

---

### useNativeTokenCount?

```ts
useNativeTokenCount?: boolean;
```

Defined in: [src/models/bedrock.ts:454](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L454)

Whether to use the native Bedrock CountTokens API.

When `true`, `countTokens()` calls the Bedrock CountTokens API for accurate counts. When `false` or not set (default), skips the API call and uses the character-based heuristic estimator.

#### Default Value

```ts
false
```

---

### strictTools?

```ts
strictTools?: boolean;
```

Defined in: [src/models/bedrock.ts:474](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/bedrock.ts#L474)

Constrain the model to emit tool names and inputs that conform to each tool’s schema.

When `true`, every tool is sent with `strict: true` and a copy of its `inputSchema` with `additionalProperties: false` added to each object type, so a free-form `{ type: 'object' }` parameter becomes one the model can only fill with `{}`. Bedrock rejects schemas that use features outside its strict subset (recursive or external `$ref`, `minimum`/`maximum`/ `multipleOf`, `minLength`/`maxLength`, `additionalProperties` other than `false`) with a 400 at request time, and compiles each new schema on first use, which can take minutes. Incompatible with citations for Anthropic models. Turns deferred tool loading off, so `Offload.defer` and the `deferredToolLoading` preset send every full spec: strict mode needs each tool’s full input schema. A `modelInfo` override of `deferredToolLoading` still wins.

#### See

-   [https://docs.aws.amazon.com/bedrock/latest/userguide/structured-output.html](https://docs.aws.amazon.com/bedrock/latest/userguide/structured-output.html)
-   [https://docs.aws.amazon.com/bedrock/latest/APIReference/API\_runtime\_ToolSpecification.html](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ToolSpecification.html)

#### Default Value

```ts
false
```

---

### modelId?

```ts
modelId?: string;
```

Defined in: [src/models/model.ts:285](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L285)

The model identifier. This typically specifies which model to use from the provider’s catalog.

#### Inherited from

[`BaseModelConfig`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md).[`modelId`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md#modelid)

---

### contextWindowLimit?

```ts
contextWindowLimit?: number;
```

Defined in: [src/models/model.ts:316](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L316)

Maximum context window size in tokens for the model.

The same fact as `modelInfo.limits.contextWindow`; setting it here is shorthand for setting it through `modelInfo`, and it wins over the shared model info. When both are set, `modelInfo` wins. When not provided, vended providers still populate it from the shared model info for callers that read `getConfig()`; `modelInfo` is the resolved view to read.

#### Inherited from

[`BaseModelConfig`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md).[`contextWindowLimit`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md#contextwindowlimit)

---

### modelInfo?

```ts
modelInfo?: ModelInfo;
```

Defined in: [src/models/model.ts:324](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/models/model.ts#L324)

Overrides for what the SDK knows about the model. Fields set here win over the shared model info and the provider; `capabilities.stateful` changes how the agent loop sends history, so set it only for a provider that keeps state server-side. `updateConfig({ modelInfo })` replaces the previous override entirely, it does not merge into it.

#### Inherited from

[`BaseModelConfig`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md).[`modelInfo`](/harness-sdk/pr-cms-54/docs/api/typescript/BaseModelConfig/index.md#modelinfo)