# Forward deployed voice AI: deciding what to optimize

**Author:** Umair Inam (Muhammad Umair), technical founder and engineer at CodeSync Labs and ReachFlyAI.

## Business problem

A production voice assistant needs to respond promptly and safely execute a task. A fast audio demo does not guarantee a correct booking. The customer needs an accurate calendar, reliable CRM state, and a predictable handoff when an integration fails.

This engineering case separates the ReachFlyAI workflow from measurements in the separate, public BookVoice AI booking simulation. No customer-identifying data or confidential architecture is included.

## Production workflow and controls

ReachFlyAI connects call handling, appointment scheduling, CRM follow-up and call analytics. The public case study describes Telnyx, WebSockets, Node.js, TypeScript, PostgreSQL and ElevenLabs. The reported approximately 5,000 processed calls represent call volume, not bookings or conversion rate.

A useful deployment boundary is:

- Telephony and media: handle the conversation, interruption and routing.
- Conversation state: retain the current valid turn and discard stale responses.
- Integrations: validate a slot, confirm with the caller, then commit through an authorized action; deduplicate retries.
- Observability: record redacted latency and result traces, identify failures, route to a human if needed.

The following are proposed acceptance criteria, not a statement that every scenario is certified or independently audited.

| Scenario | Acceptance criterion |
| --- | --- |
| Caller changes time | Only the newly confirmed slot may be committed. |
| Calendar request times out | Check result before retrying; no unverified confirmation. |
| Duplicate CRM event | One logical summary and follow-up per call. |
| Human requested | Transfer or documented fallback. |
| Caller interrupts | Old turn cannot emit a late side effect. |

## Public demo experiment: BookVoice AI

In the fictional wellness-studio booking demo, the browser uses Deepgram, a Next.js backend connects to an Agentplace agent over MCP, and Cartesia delivers synthesized speech. No real bookings or payments occur.

### Decision 1: stream audio rather than buffer the entire body

Six scripted responses measured time to the first complete PCM sample versus completion of the full HTTP audio body on the same request. The complete-body baseline is counterfactual rather than a separate provider test.

| Metric | Mean |
| --- | ---: |
| First complete sample | 216 ms |
| Complete audio body | 1,223 ms |
| Relative reduction in audio-data readiness time | 82.3% |

Across the six examples audio was ready earlier when streamed. This is not a claim about whole-conversation latency, audible playback or ReachFlyAI production performance.

### Decision 2: do not keep persistent MCP transport just because a component becomes faster

Six fresh-connection runs and six reused-connection runs completed the simulated task. Mean connection overhead fell from 1,119 ms to 102 ms, while mean end-to-end tool time increased from 3,209 ms to 7,232 ms. Retaining fresh per-request connections was the defensible decision in this experiment. Small sequential samples and provider variability limit causal conclusions.

## Lessons for customers

1. Agree on end-to-end workflow success, not a single attractive latency metric.
2. Benchmark one change at a time with a reproducible method.
3. Explicitly define safe behavior when a caller changes intent or a provider fails.
4. Roll out with limited users, monitoring, a fallback and named ownership.
5. Track confirmed bookings, qualified leads, transfers and timeouts separately; do not equate call volume with business results.

## Evidence and further reading

- [ReachFlyAI production workflow and public acceptance tests](voice-ai-booking.md)
- [BookVoice AI source and demo](https://github.com/umairinam76/bookvoice-ai-agentplace)
- [Full benchmark, raw CSV links and methodology](https://github.com/umairinam76/bookvoice-ai-agentplace/blob/main/docs/performance-report.md)
- [Forward deployed engineering guide](https://umair-portfolio-brown-one.vercel.app/blog/forward-deployed-ai-engineering)
- [Voice AI latency article](https://umair-portfolio-brown-one.vercel.app/blog/voice-ai-latency)
- [Professional portfolio](https://umair-portfolio-brown-one.vercel.app/case-studies)

## Discuss your workflow

If you are deploying AI into a real business process, share the current provider stack, the desired outcome, constraints and one redacted failure example. We can scope integration, testing, delivery and handoff.

[Portfolio](https://umair-portfolio-brown-one.vercel.app/) · [Book a discussion](https://calendly.com/umairinam76/30min) · [Upwork](https://www.upwork.com/freelancers/~01d25155cf2184ac9c) · [LinkedIn](https://www.linkedin.com/in/umair-inam-b1a064158/)
