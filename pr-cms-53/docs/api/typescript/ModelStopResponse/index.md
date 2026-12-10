Defined in: [src/hooks/events.ts:487](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L487)

Response from a model invocation containing the message and stop reason.

## Properties

### message

```ts
readonly message: Message;
```

Defined in: [src/hooks/events.ts:491](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L491)

The message returned by the model.

---

### stopReason

```ts
readonly stopReason: StopReason;
```

Defined in: [src/hooks/events.ts:495](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L495)

The reason the model stopped generating.

---

### redaction?

```ts
readonly redaction?: Redaction;
```

Defined in: [src/hooks/events.ts:501](https://github.com/strands-agents/harness-sdk/blob/main/strands-ts/src/hooks/events.ts#L501)

Optional redaction info when guardrails blocked input. When present, indicates the last user message was redacted. The redacted message is available in `agent.messages` (last message).