---
title: "Running LLMs locally: Practical LLM Performance on DGX Spark — Mozhgan Kabiri chimeh, NVIDIA"
video_id: "c5-kx2bwoCk"
url: "https://www.youtube.com/watch?v=c5-kx2bwoCk"
upload_date: "2026-04-09"
date_precision: "exact"
duration: "10:16"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1163
---

# Running LLMs locally: Practical LLM Performance on DGX Spark — Mozhgan Kabiri chimeh, NVIDIA

[Watch on YouTube](https://www.youtube.com/watch?v=c5-kx2bwoCk) · uploaded 2026-04-09 · 10:16 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/c5-kx2bwoCk-running-llms-locally-practical-llm-performance-on))

## Transcript

**[00:01](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=1s)** Hello, everyone. I'm Mozhgan Kabiri Chimeh, Developer Relations Manager at NVIDIA, where I work closely with developers building and deploying AI systems. Today, we're looking at running LLMs locally, practical LLM performance on DGX Spark.

**[00:20](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=20s)** This isn't a theoretical talk, it's a data-backed journey through the trade-offs of modern AI infrastructure. Findings are based on hands-on experiments with the goal of understanding what's actually practical on a single system.

**[00:38](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=38s)** The evolution in AI puts greater demand on developer systems, creating two main challenges. You either run out of memory or you do not have access to the right software stack, then you end up on pushing everything to the cloud or data center.

**[00:57](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=57s)** As models move from experiments to production, concerns like cost predictability, data residency, and deterministic latency take center stage. And iteration speed often depends, often depends on access to shared infrastructure.

**[01:16](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=76s)** And since your work will be scheduled against other competing workloads, it causes delays in development work as well. So the question becomes: Can we bring some of that workflow closer to where development actually happens?

**[01:31](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=91s)** To maximize developer productivity, local solutions to these challenges are required.

**[01:39](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=99s)** DGX Spark is designed from the ground up to build and run AI and can be used as a standalone system.

**[01:48](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=108s)** It's powered by the GB10 Grace Blackwell Superchip, combining CPU and GPU with a unified memory architecture. With hundred and twenty-eight gigabyte of unified memory and FP4 support, it enables developers to work with models of up to around two hundred billion parameters locally on a system that fits under the, under a desk

**[02:13](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=133s)** or on top of your desk. It runs the same NVIDIA AI software stack used in production environments, meaning workflows can move from desktop to data center or cloud with minimal changes.

**[02:29](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=149s)** The key idea here is not replacing the cloud, but bringing powerful AI development closer to the developer.

**[02:40](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=160s)** This is my setup. Everything runs locally and is reproducible. To serve the models, I used vLLM.

**[02:49](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=169s)** With the set of Qwen models across different sizes and precision formats, I ran this inside an NVIDIA optimized container. This would ensure that our environment is identical to what you would deploy in a data center.

**[03:04](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=184s)** Instead of just showing raw results, I want to show you the how.

**[03:09](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=189s)** I built an automated benchmarking harness. Every model run from one point five billion to fourteen billion follows the same strict protocol: environment isolation via Docker, three mandatory warm-up runs, and background GPU metrics logging at one-second interval.

**[03:28](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=208s)** On the left, you are looking at the orchestrator script. For every execution, the script automatically generates a unique directory using a precise timestamp and a sanitized model ID.

**[03:44](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=224s)** For every model run, it captures the full model's endpoint response and necessary metrics. On the right, you see the result, a clean versioned artifact of the run. It contains everything to verify the findings, the metadata, and the test results from the benchmarks.

**[04:06](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=246s)** On the lower right, you can see an example command for getting things started.

**[04:13](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=253s)** Now, let's look at the actual measurement logic. In an AI application, end-to-end latency is important, but time to first token is the metric that defines the user's perceived performance.

**[04:29](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=269s)** If the first token arrives instantly, the application feels responsive, and the script here shows how we timestamp the very first chunk of a streaming response. In this script, we are not just calling an API and waiting for a result, we are explicitly handling the streaming response from the vLLM server.

**[04:54](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=294s)** If you look at the highlighted block in the stream_once function, you'll see the timestamping logic.

**[05:03](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=303s)** To explore this in practice, I ran a series of experiments using vLLM on DGX Spark. I tested different models from the smaller instruction models to larger optimized variants, all under the same setup.

**[05:19](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=319s)** Everything was served locally. The goal here wasn't to push theoretical limits, but to understand realistic behavior in a developer workflow. Let's dive into the raw performance data I captured.

**[05:34](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=334s)** This bar chart represents the completion token per second across the test suite.

**[05:42](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=342s)** At the far left, you see the one point five billion instruct model delivering a massive sixty-one point seventy-three tokens per second. But the most interesting data point for us is the fourteen billion NVFP4 model Despite being nearly ten times larger than

**[06:07](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=367s)** the one point five billion model, it still achieves twenty point nineteen tokens per second.

**[06:16](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=376s)** I would say this is a critical engineering sweet spot. By leveraging NVIDIA's NVFP4 four-bit floating-point quantization, we were-- we are able to maintain a sophisticated high-intelligent model at a throughput that is still faster than the average human reading speed.

**[06:39](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=399s)** What becomes very clear here is how aggressively throughput drops as model scale-- as models scale and how much quantization helps. Have a look at the fourteen billion base model.

**[06:56](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=416s)** It drops to just eight point forty tokens per second.

**[07:01](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=421s)** This proves that on Blackwell archite-- on Blackwell hardware, the choice of quantization format is just as important as the hardware itself. It's what allows the DGX Spark to bridge the gap between research toy and production prototyping engine.

**[07:20](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=440s)** The Spark allowed me to experiment with different precision formats locally and understand the trade-offs in the real-time.

**[07:31](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=451s)** While throughput is a measure of raw power, time to first token is the metric that defines user experience. It determines whether an application feels instant or broken. In other words, it reflects how quickly the model starts responding.

**[07:51](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=471s)** As we see in the results, the DGX Spark delivers exceptional responsiveness.

**[07:58](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=478s)** The increase for larger models is expected. More parameters mean more computation before the first token is generated.

**[08:07](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=487s)** Out of all from this chart, the interesting ones is a comparison between the fourteen billion parameter models, the base model, and the NVFP4 model. As we can see, as we can see, the fourteen billion NVFP4 is three point four times faster to first token than

**[08:33](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=513s)** the unoptimized fourteen base model. A key takeaway here from this data is that memory capacity is not the same as the memory bandwidth. While the DGX Spark's hundred and twenty-eight gigabytes of unified memory allows us to fit massive models up to two hundred billion parameters, our throughput

**[08:58](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=538s)** is still governed by how efficiently we can move data.

**[09:04](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=544s)** This is why NVFP4 is the hero here.

**[09:10](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=550s)** It effectively increases our intelligence per byte, allowing a fourteen billion model to feel as responsive as much smaller one.

**[09:23](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=563s)** After running all of these, three things stood out to me on when to use the DGX Spark. For steady-state workloads, privacy-sensitive data, and rapid prototyping. It allows you to build and fine-tune locally with the exact same software stack used in DGX Cloud.

**[09:47](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=587s)** Visit build.nvidia.com/spark to access the playbooks and software stack I used for these benchmarks. And in one line, run locally, iterate quickly, and when ready, scale to data center or cloud.

**[10:04](https://www.youtube.com/watch?v=c5-kx2bwoCk&t=604s)** That's the workflow DGX Spark enables.
