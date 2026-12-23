# Voice AI for appointment booking and CRM follow-up

By Muhammad Umair, founder and lead engineer of ReachFlyAI

[Hire Muhammad U. on Upwork](https://www.upwork.com/freelancers/~01d25155cf2184ac9c) · [Connect with Umair Inam on LinkedIn](https://www.linkedin.com/in/umair-inam-b1a064158/)

## ReachFlyAI in production

A caller asks for an appointment. Halfway through the conversation, they change the time. What should appear on the calendar, and what should the person following up see in the CRM?

I built ReachFlyAI to connect these parts of a call. The platform has processed approximately **5,000 calls** across businesses. That figure measures call volume. It includes calls that did not result in a booking.

I built the telephony and audio streaming layer, scheduling integrations, CRM workflows, live transfers and call analytics. The stack includes Telnyx, WebSockets, Node.js, TypeScript, PostgreSQL and ElevenLabs.

### How I test a booking workflow

These are example acceptance tests you can use with a test number and a sandbox calendar.

| Caller or system event | What to verify |
| --- | --- |
| “Actually, can we do Thursday instead?” | The agent checks the new slot and reads it back. Only the confirmed appointment appears. |
| The calendar times out after a booking request | The agent checks whether the booking succeeded before retrying. The caller hears no unverified confirmation. |
| “Can you put me through to someone?” | The call routes to the right team. There is a fallback if nobody picks up. |
| The CRM receives the same call event twice | The contact has one summary and one follow-up task for that call. |

## BookVoice AI, a public engineering demo

[BookVoice AI](https://github.com/umairinam76/bookvoice-ai-agentplace) lets you inspect a separate browser-based booking assistant for a fictional wellness studio. It simulates appointments. It makes no real reservations or payments.

The browser sends speech through Deepgram, the Next.js app talks to an Agentplace agent over MCP, and Cartesia streams the spoken reply. The caller can review the request before confirming it.

### How much sooner was audio ready?

I measured six scripted responses. For each response, I recorded when the first usable audio sample arrived and when the full response finished downloading.

| Audio milestone | Mean time |
| --- | ---: |
| First usable PCM sample | 216 ms |
| Complete audio body | 1,223 ms |

Streaming made audio data available **82.3% sooner** on this benchmark. The test measures one stage of speech synthesis delivery. It excludes the rest of the conversation and does not measure ReachFlyAI phone latency.

[Read the benchmark and methodology](https://github.com/umairinam76/bookvoice-ai-agentplace/blob/main/docs/performance-report.md) · [Inspect the voice session code](https://github.com/umairinam76/bookvoice-ai-agentplace/blob/main/src/lib/voice-session.ts)

## Planning a build or fixing an existing agent?

For a new AI receptionist, share your phone provider, calendar, CRM and the steps a caller should be able to complete. For a Vapi or Retell AI issue, share a redacted example of where the conversation stalled or the wrong action occurred. Leave out credentials and caller details.

[Hire Muhammad U. on Upwork](https://www.upwork.com/freelancers/~01d25155cf2184ac9c) · [Connect with Umair Inam on LinkedIn](https://www.linkedin.com/in/umair-inam-b1a064158/)
