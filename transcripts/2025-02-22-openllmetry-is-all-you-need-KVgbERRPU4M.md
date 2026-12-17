---
title: "OpenLLMetry is all you need"
video_id: "KVgbERRPU4M"
url: "https://www.youtube.com/watch?v=KVgbERRPU4M"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "9:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1479
---

# OpenLLMetry is all you need

[Watch on YouTube](https://www.youtube.com/watch?v=KVgbERRPU4M) · uploaded 2025-02-22 · 9:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/KVgbERRPU4M-openllmetry-is-all-you-need))

## Transcript

**[00:01](https://www.youtube.com/watch?v=KVgbERRPU4M&t=1s)** Hey everyone, I'm Nir, the CEO of Traceloop, and today I'm going to talk to you a bit about OpenLLMetry, which is a nice open source project we've built.

**[00:09](https://www.youtube.com/watch?v=KVgbERRPU4M&t=9s)** You can probably hear from the name OpenLLMetry that it originates in another project called OpenTelemetry. And in case you're not familiar with OpenTelemetry, I'm going to spend the next couple of minutes explaining to you what OpenTelemetry is.

**[00:22](https://www.youtube.com/watch?v=KVgbERRPU4M&t=22s)** So, you know, we're not talking about GenAI yet. We're not talking, talking about LLMs, just plain simple cloud observability. OpenTelemetry is an open source project. It's, uh, maintained by the CNCF.

**[00:34](https://www.youtube.com/watch?v=KVgbERRPU4M&t=34s)** It's one of the largest projects, uh, out there after Kubernetes, eh, that is maintained by the CNCF, and it standardizes a way to do cloud observability, um, in your, you know, cloud environment.

**[00:49](https://www.youtube.com/watch?v=KVgbERRPU4M&t=49s)** Currently, it's supported by every major observability platform from Splunk, Datadog, Dynatrace, New Relic, Grafana, Honeycomb, and many, many others. So if you're using OpenTelemetry, you can use it in conjunction with any of these platforms, uh, pretty easily.

**[01:04](https://www.youtube.com/watch?v=KVgbERRPU4M&t=64s)** But what is OpenTelemetry exactly? OpenTelemetry is a protocol, first and foremost, that, uh, standardizes the way to do logging metrics and traces, uh, in your, uh, cloud application. Logging, I think, uh, I don't need to explain to you what is, what is logging exactly, uh, because if you've ever written some Python, you know, script and you've, you've

**[01:26](https://www.youtube.com/watch?v=KVgbERRPU4M&t=86s)** written print, then, then you've done some logging. So logging is an arbitrary event that you can send, uh, anytime you want, uh, in the life cycle, lifetime of your application, and it just emitted as is, and you can view it, uh, later on, possibly with some metadata.

**[01:43](https://www.youtube.com/watch?v=KVgbERRPU4M&t=103s)** Metrics, on the other hand, is completely different. Metrics is something you wanna see on an aggregate level. You wanna see how it behaves across days or across users or, you know, whatever you want.

**[01:53](https://www.youtube.com/watch?v=KVgbERRPU4M&t=113s)** And when we're thinking about metrics in the traditional cloud world, we are probably talking about CPU usage, uh, memory usage, or, um, latency. And if we wanna, you know, talk a bit about GenAI, if you're thinking about which metrics, uh, we wanna see when we are, uh, building a GenAI-based applications, it's probably things like token usage, latency,

**[02:16](https://www.youtube.com/watch?v=KVgbERRPU4M&t=136s)** error rate, uh, and so on. Lastly, OpenTelemetry defines tracing. Actually, this was the first thing that was defined, uh, with, uh, OpenTelemetry, but, uh, it's the, uh, I would say the least trivial one.

**[02:31](https://www.youtube.com/watch?v=KVgbERRPU4M&t=151s)** So tracing is basically tracking of a multi-step process. So again, thinking about, you know, cloud environments, you have microservices, they're talking to each other, and you wanna see some process that spans across multiple microservices.

**[02:43](https://www.youtube.com/watch?v=KVgbERRPU4M&t=163s)** You wanna use a trace for that. And then you can see, you know, how a certain request coming from the user is processed across these, uh, microservices. Uh, specifically for GenAI, I think tracing is actually pretty common because we ha-- we are using, you know, a lot of multi-step processes, whether it's chains or workflows, uh, or even,

**[03:04](https://www.youtube.com/watch?v=KVgbERRPU4M&t=184s)** you know, agents or multi-step processes that ma-- that, uh, interact and run, uh, tools.

**[03:13](https://www.youtube.com/watch?v=KVgbERRPU4M&t=193s)** So yeah, logging metrics and traces, this is what OpenTelemetry as a protocol defined.

**[03:20](https://www.youtube.com/watch?v=KVgbERRPU4M&t=200s)** But it doesn't stop there because, you know, what can you do with a protocol? So OpenTelemetry is also an ecosystem, and it contains, uh, SDKs, instrumentations, and collectors. SDKs are the way you can, you know, manually send out these logs, metrics, and traces, uh, from your application.

**[03:38](https://www.youtube.com/watch?v=KVgbERRPU4M&t=218s)** It-- OpenTelemetry currently has eleven different languages, uh, supported in eleven different languages, uh, of SDKs from Python, TypeScript, Go, C++, and many others. You know, every language you're probably using has an OpenTelemetry SDK.

**[03:56](https://www.youtube.com/watch?v=KVgbERRPU4M&t=236s)** Instrumentations are a way to do this automatically. So remember, if you're using an SDK and you're, you wanna send out logs, metrics, and traces, you need to do it manually.

**[04:05](https://www.youtube.com/watch?v=KVgbERRPU4M&t=245s)** You need to actually send out a log or emit a trace or a span, uh, or a metric. But instrumentations can do it, uh, automatically, and we're gonna, we're gonna talk about it in a bit.

**[04:16](https://www.youtube.com/watch?v=KVgbERRPU4M&t=256s)** And lastly, collectors allow you to do some processing to your observability data before you send it out to whatever, uh, uh, observability platform you're using.

**[04:28](https://www.youtube.com/watch?v=KVgbERRPU4M&t=268s)** So what are instrumentations? Instrumentations are a way, as I said, to automatically get some observability data, some visibility into, uh, some parts of your application. Let's say you have-- you're using a, an SQL server, then you can use an instrumentation for that SQL server like Postgres and get some, uh, logs, metrics, and traces automatically.

**[04:53](https://www.youtube.com/watch?v=KVgbERRPU4M&t=293s)** Uh, the way these instrumentations work is that they monkey patch the client library that you're using within your application and then emit all the data that is, that, that you wanna, probably wanna see in your, uh, in, in your observability platform.

**[05:07](https://www.youtube.com/watch?v=KVgbERRPU4M&t=307s)** Everything happens on the application side, and they're designed, uh, magnificently on an engineering level so that, uh, the latency impact is almost negligible and, uh, you get a, you know, a nice view of everything that's happening in your system without doing anything.

**[05:26](https://www.youtube.com/watch?v=KVgbERRPU4M&t=326s)** Collectors are, uh, self-deployable components you can deploy in your own, uh, you know, cloud environment, on Kubernetes or whatever you want, and can provide you some pre-processing before you send data out to whatever, you know, platform you're using.

**[05:42](https://www.youtube.com/watch?v=KVgbERRPU4M&t=342s)** For example, if you want to filter out some data that is not important for you, or you want to obscure PII or obscure sensitive data and hide it, you can use a collector to do it.

**[05:51](https://www.youtube.com/watch?v=KVgbERRPU4M&t=351s)** And, and those, you know, ready-made components that you can just deploy, and they're completely open source, have a lot of these, uh, features just built in. And lastly, if you also wanna send this out, send the, you know, the observability data out to multiple providers, you can also do it with a collector.

**[06:08](https://www.youtube.com/watch?v=KVgbERRPU4M&t=368s)** I think at this point you're probably asking me, "Hey, Nir, you talked a lot about OpenTelemetry, but we are in a GenAI conference. What, what does that has to do with, with GenAI?"

**[06:17](https://www.youtube.com/watch?v=KVgbERRPU4M&t=377s)** This is where OpenLLMetry comes in. We took this amazing project called OpenTelemetry and extended it to support a lot of, you know, GenAI, uh, frameworks, uh, foundation models, and, uh, vector databases that some of, you know, you can see some of the logos, uh, that, of the instrumentations we built here.

**[06:37](https://www.youtube.com/watch?v=KVgbERRPU4M&t=397s)** So we extended it to support all of these, you know, amazing products. And because we are relying on OpenTelemetry, you can then get observability in whatever platform you're using.

**[06:47](https://www.youtube.com/watch?v=KVgbERRPU4M&t=407s)** You wanna, you wanna see, you know, traces within Datadog? Just use OpenLLMetry. You wanna see them in Sentry? You wanna see them in Grafana Tempo or in Dynatrace? Just, you know, just use OpenLLMetry, configure it correctly, and that's it.

**[06:59](https://www.youtube.com/watch?v=KVgbERRPU4M&t=419s)** You get logs, metrics, and traces automatically in your favorite platform. It's kinda nice.

**[07:07](https://www.youtube.com/watch?v=KVgbERRPU4M&t=427s)** Um, we've worked, we've worked a lot on, on, on building the instrumentations with our community, and now we have more than forty different, uh, providers. So we're talking about foundation models like OpenAI, Anthropic, Cohere, Gemini, Bedrock, and many others.

**[07:21](https://www.youtube.com/watch?v=KVgbERRPU4M&t=441s)** Uh, we're also talking about vector databases like Pinecone, Chroma, and many others. And we're also, we also have, uh, support for frameworks like LangChain, LlamaIndex, CrewAI, and Haystack. So, uh, you have, you know, the instrumentations that automatically emit logs, metrics, and traces, and then just connect it to whatever platform you want, and you get it, uh, out

**[07:42](https://www.youtube.com/watch?v=KVgbERRPU4M&t=462s)** of the box. And remember, because these are instrumentations, it's, it's kinda done automatically, so, uh, it's, it's pretty cool. It's like a magic.

**[07:53](https://www.youtube.com/watch?v=KVgbERRPU4M&t=473s)** Just, just to give you an example, what, what is, what an instrumentation for, let's say, Pinecone would look like. So, uh, if the, the Pinecone instrumentation will contain, you know, ways to see the queries going out to Pinecone, uh, see indexing, uh, happening within Pinecone, and also inve-- and also ability to investigate vectors returned from Pinecone.

**[08:15](https://www.youtube.com/watch?v=KVgbERRPU4M&t=495s)** So you wanna see, you know, the data, the distances, uh, the vector distances that Pinecone returned, or, uh, scores, latencies, all of these are available in the standard OpenTelemetry format.

**[08:28](https://www.youtube.com/watch?v=KVgbERRPU4M&t=508s)** So OpenLLMetry, it's, it's a great, you know, way to, to connect, uh, LLM-based applications to whatever platform you're currently using. And because it's a standard protocol, you're, you're never tied to a specific platform.

**[08:44](https://www.youtube.com/watch?v=KVgbERRPU4M&t=524s)** You can easily switch between platforms. It's just a matter of, you know, a configuration change, uh, because all of the platforms that support OpenTelemetry, uh, support with the same, with the exact same format.

**[08:56](https://www.youtube.com/watch?v=KVgbERRPU4M&t=536s)** Uh, that's it. If you have any questions, uh, I'm available. I will be in the conference. I'm available in the conference or otherwise at, uh, [REDACTED:email_address]. Thank you very much.
