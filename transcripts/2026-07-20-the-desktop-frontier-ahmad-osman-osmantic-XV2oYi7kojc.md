---
title: "The Desktop Frontier — Ahmad Osman, Osmantic"
video_id: "XV2oYi7kojc"
url: "https://www.youtube.com/watch?v=XV2oYi7kojc"
upload_date: "2026-07-20"
date_precision: "exact"
duration: "18:02"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2581
---

# The Desktop Frontier — Ahmad Osman, Osmantic

[Watch on YouTube](https://www.youtube.com/watch?v=XV2oYi7kojc) · uploaded 2026-07-20 · 18:02 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/XV2oYi7kojc-desktop-frontier))

## Transcript

**[00:00](https://www.youtube.com/watch?v=XV2oYi7kojc&t=0s)** [upbeat music] Hey everyone. We are about to start this presentation.

**[00:17](https://www.youtube.com/watch?v=XV2oYi7kojc&t=17s)** Uh, it's called the Desktop Frontier, and, um,

**[00:23](https://www.youtube.com/watch?v=XV2oYi7kojc&t=23s)** it's basically about where we started and how far we've come with local and open source models. Um,

**[00:35](https://www.youtube.com/watch?v=XV2oYi7kojc&t=35s)** how many like... J- just a quick question. How many of you here follow me on X? [audience cheering]

**[00:42](https://www.youtube.com/watch?v=XV2oYi7kojc&t=42s)** I'm, I'm amazing. Love you all. Love you all. Uh, so you know, I sometimes every now and then I would say a prediction. Uh, here is a new one.

**[00:52](https://www.youtube.com/watch?v=XV2oYi7kojc&t=52s)** Within roughly 18 months, we are gonna have the equivalent of GLM 5.2 class intelligence running on a single RTX 5090 with 32 gigabytes of VRAM. Um, that's basically late 2027.

**[01:10](https://www.youtube.com/watch?v=XV2oYi7kojc&t=70s)** Um, this, this is conservative. We might actually get there faster.

**[01:17](https://www.youtube.com/watch?v=XV2oYi7kojc&t=77s)** So, um, you know, for a long time, uh, the story has been bigger models, bigger models, bigger models. How can we get to the next five trillion? How can we get to the 20 trillion?

**[01:29](https://www.youtube.com/watch?v=XV2oYi7kojc&t=89s)** And I'm not saying that there won't ever be like a gap between frontier intelligence, um, and, um, you know, open source models. There will always be a gap. But that gap, um, will shrink and the efficiency of the models will get exponentially better.

**[01:51](https://www.youtube.com/watch?v=XV2oYi7kojc&t=111s)** So the, the term that I like to think about is impact per parameter. Um, you know, what capability are we talking about? What could the model do? Um, what footprint, like hardware footprint did it have last year in comparison to now?

**[02:10](https://www.youtube.com/watch?v=XV2oYi7kojc&t=130s)** And, uh, what hardware does that use, and what hardware did it need to use a year ago? And, uh, you know, are we moving down for the same kind of quality on the, on that hardware?

**[02:23](https://www.youtube.com/watch?v=XV2oYi7kojc&t=143s)** Again, as I was saying earlier, I used to run Llama 2 on an RTX 3090. It's now running Qwen 3.5, 3.6, 27 billion parameter. That's better than Llama 3 405.

**[02:35](https://www.youtube.com/watch?v=XV2oYi7kojc&t=155s)** That's a 400 billion plu- 400 billion-plus parameters model that you beat with a 27 billion parameter model a year and a half after.

**[02:48](https://www.youtube.com/watch?v=XV2oYi7kojc&t=168s)** So, um, yeah, as I was saying, similar capabilities are moving into smaller hardware footprint. Um,

**[02:56](https://www.youtube.com/watch?v=XV2oYi7kojc&t=176s)** benchmark scores are one thing, but also, you know, a year ago, this time a year ago, we didn't have any local models that were able to successfully run within Claude Code, right?

**[03:10](https://www.youtube.com/watch?v=XV2oYi7kojc&t=190s)** It wasn't until GLM 4.5 that came out in late July, and GLM 4.5 Air required at least four RTX, uh, 3090s or an RTX PRO 6000. Now that footprint for hardware is not needed anymore.

**[03:27](https://www.youtube.com/watch?v=XV2oYi7kojc&t=207s)** All that you need is a single RTX 3090, 5090, and you have something much more capable, much more intelligent. So is this trend just random or is there more to it?

**[03:41](https://www.youtube.com/watch?v=XV2oYi7kojc&t=221s)** That's a question that everyone should ask. Um, um, is it just by, by random chance that we've gotten this far from models that were- weren't able to sustain more than four thousand, um, tokens in terms of context lengths, and now we have things that are million param- million, uh, tokens locally on your hardware that you own.

**[04:06](https://www.youtube.com/watch?v=XV2oYi7kojc&t=246s)** It's not by chance, you know, it's not just a coincidence that we got here. Um, there is research being done. There is efficiency gains to be made. There are architecture hacks that compound, and they will continue to compound.

**[04:21](https://www.youtube.com/watch?v=XV2oYi7kojc&t=261s)** And, uh, I think I like this line. It's not that small models are beating big models, it's that newer, more efficient models are beating older, less efficient ones.

**[04:33](https://www.youtube.com/watch?v=XV2oYi7kojc&t=273s)** Uh, so yeah, capability density, uh, is, you know, the literature I back this up with. Uh, uh, Nature Machine Intelligence, uh, calls this pattern densing law. And, uh, basically, um, you know, every three and a half months, we are having 50% fewer parameters.

**[04:55](https://www.youtube.com/watch?v=XV2oYi7kojc&t=295s)** Whether that's in dense or activated, that's a different story. But we are getting way more intelligence out of the models that we're running.

**[05:09](https://www.youtube.com/watch?v=XV2oYi7kojc&t=309s)** So, you know, right now we're at, at, uh, GLM 5.2. That's, uh, our, you know, biggest player. And, um, it's 744 billion parameters total with only 40 billion parameter activated, and that supports up to one million context lengths.

**[05:26](https://www.youtube.com/watch?v=XV2oYi7kojc&t=326s)** You can run this in NVFP4 on a machine, uh, on a DGX Station or on a server with eight RTX PRO 6000s. That's something that you-- like a DGX Station is something that you can sit under your desk, and it's running this kind of frontier intelligence.

**[05:43](https://www.youtube.com/watch?v=XV2oYi7kojc&t=343s)** Whether, you know, it, it's a on one benchmark it actually beats GPT 5.5 extra high. Doesn't that mean that we're getting somewhere with local and open source models that we can compete with the frontier?

**[05:56](https://www.youtube.com/watch?v=XV2oYi7kojc&t=356s)** That we're not that far off from the best that you can get from the cloud?

**[06:02](https://www.youtube.com/watch?v=XV2oYi7kojc&t=362s)** We also have Nemotron 3 Ultra, which proved that NVFP4 training, more efficient training can be done on, uh, on, on hardware, right? That's, that's very important. That means that the footprint even for training these models, for fine-tuning them, for making small and specialized models as I was talking earlier, could be more efficient, could be done cheaper, and

**[06:22](https://www.youtube.com/watch?v=XV2oYi7kojc&t=382s)** could be, you know, could deliver you value in terms of economics way sooner or, you know, for much less money than you used to.

**[06:33](https://www.youtube.com/watch?v=XV2oYi7kojc&t=393s)** Yeah. So, you know, again, Llama 2, uh, that was a 70 billion parameter model. If you try to run that right now, you're, you're-- you'd laugh at it, right?

**[06:41](https://www.youtube.com/watch?v=XV2oYi7kojc&t=401s)** That used to take eight RTX 3090s to load up, and it-- those same eight RTX 3090s could run something like 15 parallel agents right now with Qwen 3.5-27B. That's, that's a massive jump in terms of performance gains.

**[06:58](https://www.youtube.com/watch?v=XV2oYi7kojc&t=418s)** Um, so the densing law basically means that we have similar or better, um, capabilities with significantly fewer parameters. That's the impact per parameter, as I was saying. I want everybody to leave here thinking about this term and, you know, thinking where are we gonna get a year from today?

**[07:19](https://www.youtube.com/watch?v=XV2oYi7kojc&t=439s)** As I was saying earlier, everyone here has a phone I'm assuming. Raise your hand if you have a phone.

**[07:25](https://www.youtube.com/watch?v=XV2oYi7kojc&t=445s)** If, if you didn't raise your hand, we know you lie about other things as well. So come on, guys.

**[07:31](https://www.youtube.com/watch?v=XV2oYi7kojc&t=451s)** So, you know, you can ri- you can now run GPT-4o quality on your iPhone. That, that's massive. That thing required data centers to serve. So why wouldn't you invest, you know, in Sovereign AI?

**[07:48](https://www.youtube.com/watch?v=XV2oYi7kojc&t=468s)** Why wouldn't you as a consumer, as an individual, as a small-sized business, middle-sized business enterprise, why wouldn't you want to be in control of the models that you run?

**[07:59](https://www.youtube.com/watch?v=XV2oYi7kojc&t=479s)** Why wouldn't you want to make sure that nothing gets taken away from you? That every little thing can be optimized for you later on. That the performance gains can be made specially and specifically for your use cases, and that you can save more money that way in the long run.

**[08:19](https://www.youtube.com/watch?v=XV2oYi7kojc&t=499s)** And, you know, ODS for consumers, it's basically the way that we support individuals, but enterprises also. And I think that there is something that we like as a community we need to think about deeply.

**[08:33](https://www.youtube.com/watch?v=XV2oYi7kojc&t=513s)** We need enterprises for open-source AI to win. We need these people that are using the cloud right now, that are basically supporting data centers being built for cloud providers to come on this side, to own their own hardware, to own the stack fully end-to-end so that we can keep delivering open-source models.

**[08:54](https://www.youtube.com/watch?v=XV2oYi7kojc&t=534s)** So that there is an incentive for open-source providers to actually come up with models so that we can come up with new licenses that allows open source to thrive and...

**[09:08](https://www.youtube.com/watch?v=XV2oYi7kojc&t=548s)** So again, um, open weight and the frontier I think I-- Yeah, sorry, that was a misclick. Um, you know, so smaller models started punching above their weight after Llama 2 with Mistral 7B, one of my favorite models.

**[09:23](https://www.youtube.com/watch?v=XV2oYi7kojc&t=563s)** If you try to build with that model right now in, um, Claude Code or OpenCode, it's not gonna work. But it used to take so much in terms of hardware, right?

**[09:34](https://www.youtube.com/watch?v=XV2oYi7kojc&t=574s)** That you would now get from a 9B milli-- model that I can run with Telegram, with-- or with Hermes, for example, and, uh, do a lot of stuff with.

**[09:44](https://www.youtube.com/watch?v=XV2oYi7kojc&t=584s)** So, so we've come a long way. Uh, we had that. We had Mixtral 8x7B, which, you know, everybody knows is an MoE. Then the progression went, uh, from that to Llama 3.

**[09:56](https://www.youtube.com/watch?v=XV2oYi7kojc&t=596s)** You know, Llama 3 8B was one of my favorites. Still is. Um, it had unique identity in my opinion. Uh, then we had like the 70 billion, which was like the, the thing that I would run basically on my eight RTX 3090s at home.

**[10:10](https://www.youtube.com/watch?v=XV2oYi7kojc&t=610s)** Then there was like the 405, the 400 billion-plus parameter Llama 3 which again required a lot of hardware and if you put it now against Qwen 3.5, the 27 billion parameter would lose against it.

**[10:24](https://www.youtube.com/watch?v=XV2oYi7kojc&t=624s)** That's in the span of what? Two years? Two years and some?

**[10:28](https://www.youtube.com/watch?v=XV2oYi7kojc&t=628s)** No, I think, I think less than two years. That's summer 2024 to March 2026. That's, uh, that's about 21 months. And the next big thing in my opinion, Gemma 2-27B and then we had the Qwen 2.5 and that, that was the moment that I was like, "Okay, we actually are making progress," and the gap was shrinking between

**[10:49](https://www.youtube.com/watch?v=XV2oYi7kojc&t=649s)** open-source models and, uh, the frontier. Uh, really Llama 3 saved like, you know, it really helped us a lot and then, um, Qwen 2.5 delivered a massive improvement and there was a lot of fine-tuning and experiments that could be done on that one.

**[11:05](https://www.youtube.com/watch?v=XV2oYi7kojc&t=665s)** There was amazing papers and, um, they helped the community im-immensely in my opinion.

**[11:12](https://www.youtube.com/watch?v=XV2oYi7kojc&t=672s)** Then the next big thing was DeepSeek-R1 in my opinion, and the reasoning becoming something that you can run at home. That was a massive MoE, almost 700 billion parameters.

**[11:22](https://www.youtube.com/watch?v=XV2oYi7kojc&t=682s)** Um, you know, you had to have like a very beefy server to actually get it up and running. Um, and then, you know, the improvements that came from just

**[11:33](https://www.youtube.com/watch?v=XV2oYi7kojc&t=693s)** more training on that one and DeepSeek-R1 that was released in May last year made massive jump again. So it showed that post-training could deliver more improvements on the same, on the same checkpoints.

**[11:53](https://www.youtube.com/watch?v=XV2oYi7kojc&t=713s)** Then GPT open source like gpt-oss-120b. Anyone remembers that one from last summer? Yeah.

**[12:01](https://www.youtube.com/watch?v=XV2oYi7kojc&t=721s)** Nobody here used it Come on, guys. I, I need some help here. [laughs]

**[12:07](https://www.youtube.com/watch?v=XV2oYi7kojc&t=727s)** Um, it was, it was, it was one of the first open source models that were able to successfully do tool calling. Um, and, uh, it was a step forward.

**[12:17](https://www.youtube.com/watch?v=XV2oYi7kojc&t=737s)** It showed us that we can do more with, uh, with the hardware that we have at running at home. Uh, that was a footprint shift, right? From like, you know, that massive 700 billion parameters DeepSeek, uh, R1 that was, yeah, 671 billion parameters to something that was one-fifth, one-sixth of its size.

**[12:36](https://www.youtube.com/watch?v=XV2oYi7kojc&t=756s)** And gpt-oss was comparable, maybe better, more agentic performance. Um,

**[12:48](https://www.youtube.com/watch?v=XV2oYi7kojc&t=768s)** then the moment of, uh, Qwen 3.5, that's 39.7... That's three-- That's 397 billion parameters. Uh, that's, uh, that's a beefy MoE. And, uh, you know, what's funny is that about, uh, it's about 15 times the size of, uh, that Qwen 3.6.

**[13:08](https://www.youtube.com/watch?v=XV2oYi7kojc&t=788s)** And I'm-- here I'm comparing 3.5 to 3.6 of the dense 27 billion parameter model, and that dense model beats it. And that dense model has 40% higher number of activated parameters, so it's not that far off.

**[13:24](https://www.youtube.com/watch?v=XV2oYi7kojc&t=804s)** That's massive amount of performance gains in a very small amount of time with massively different footprint in terms of hardware, uh, requirements. And that trend happened in like what?

**[13:36](https://www.youtube.com/watch?v=XV2oYi7kojc&t=816s)** Two, three months. So, you know, how far could we go from here? Um, how far before we get to, you know, uh, a recent model that there were some, uh, news about, you know, that is, uh, finally relaunched again?

**[13:51](https://www.youtube.com/watch?v=XV2oYi7kojc&t=831s)** How far before open source delivers something of that quality that you could run on your own hardware and you can control and will not be taken away from you and will not refuse a request from you?

**[14:08](https://www.youtube.com/watch?v=XV2oYi7kojc&t=848s)** So again, these are just the-- some benchmarks where you can see that an iteration on the 27 billion parameter model, a little bit more post-training improved it across all benchmarks and made it win against a model that is almost 15 size-- for 15 times its size.

**[14:32](https://www.youtube.com/watch?v=XV2oYi7kojc&t=872s)** And again, remember, this is 27 billion parameters activated versus 17 billion parameter activated. It's still massively the same amount. Like, you know, it's, it's only 40% less in terms of the amount of time it would take to process things, but it's 15 times smaller.

**[14:50](https://www.youtube.com/watch?v=XV2oYi7kojc&t=890s)** That's a lot. So again, um, how long until the prediction I made earlier becomes plausible when I said that we're gonna have the equivalent of GLM 5.2 running on an RTX, uh, 5090?

**[15:06](https://www.youtube.com/watch?v=XV2oYi7kojc&t=906s)** This is the math. Seventeen months. And this is a conservative math. Uh, earlier this year in December, I had a, um, a very viral post that I predicted that we're gonna have the quality of, uh, Opus 4.5 running locally at home on a single RTX, uh, PRO 6000.

**[15:24](https://www.youtube.com/watch?v=XV2oYi7kojc&t=924s)** That happened by March. [laughs] So a question, um, hardware purchases today, does it get more valuable as models become more efficient and smaller in size? [laughs]

**[15:43](https://www.youtube.com/watch?v=XV2oYi7kojc&t=943s)** That's a good question. So why are you funding other people to build data centers so that you can subscribe to them and pay subsidized tokens and then later on get- [clapping] Th- those subsidies are gonna go away, and you're not gonna be able to run those models, and they will have so many limi-limitations.

**[16:02](https://www.youtube.com/watch?v=XV2oYi7kojc&t=962s)** So might as well ask yourself, why not own the hardware yourself and be in control?

**[16:07](https://www.youtube.com/watch?v=XV2oYi7kojc&t=967s)** Um, so yeah, the forward-looking question is basically, what will a DGX Station be able to run in three, six, 12, 18 months from now? That's something that there is a reason that I'm not selling any of my RTX 3090s if you follow me, and I have a lot of hardware, guys.

**[16:22](https://www.youtube.com/watch?v=XV2oYi7kojc&t=982s)** Um, but I'm interested in seeing what I could do with them in a year or two from now, more than in the amount of money I would get for them today.

**[16:32](https://www.youtube.com/watch?v=XV2oYi7kojc&t=992s)** This is not a financial advice, by the way. Like, let me make that very clear. [laughs]

**[16:36](https://www.youtube.com/watch?v=XV2oYi7kojc&t=996s)** Um, so yeah. Um, the desk-sized frontier potential, um, you know. An NVIDIA DGX Station could run a lot of, uh... Today it could run GLM 5.2. What will it be able to run tomorrow, six months, 18 months, two years from today?

**[16:53](https://www.youtube.com/watch?v=XV2oYi7kojc&t=1013s)** We know that, you know, RTX 3090s, Ampere, uh, architecture from 2020 sells at a higher value than MSRP today and is still being utilized for a lot of use cases.

**[17:06](https://www.youtube.com/watch?v=XV2oYi7kojc&t=1026s)** So what will a DGX Station, the actively developed Blackwell architecture, will be able to run in a few months, a couple of years?

**[17:16](https://www.youtube.com/watch?v=XV2oYi7kojc&t=1036s)** That's a good question. So the question you have to ask yourself, um, if an RTX 5090 with 32 gigabytes of VRAM runs in the equivalent of a GLM 5.2 in 18 months.

**[17:30](https://www.youtube.com/watch?v=XV2oYi7kojc&t=1050s)** And this is the question that everybody should be asking themselves, and I want you all to be looking at the screen, taking this very seriously. Okay?

**[17:40](https://www.youtube.com/watch?v=XV2oYi7kojc&t=1060s)** Should you buy a GPU? [clapping] Thank you. [outro jingle]
