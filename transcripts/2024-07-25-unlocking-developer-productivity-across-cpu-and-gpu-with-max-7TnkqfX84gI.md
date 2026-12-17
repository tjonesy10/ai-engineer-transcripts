---
title: "Unlocking Developer Productivity across CPU and GPU with MAX: Chris Lattner"
video_id: "7TnkqfX84gI"
url: "https://www.youtube.com/watch?v=7TnkqfX84gI"
upload_date: "2024-07-25"
date_precision: "exact"
duration: "18:33"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3633
---

# Unlocking Developer Productivity across CPU and GPU with MAX: Chris Lattner

[Watch on YouTube](https://www.youtube.com/watch?v=7TnkqfX84gI) · uploaded 2024-07-25 · 18:33 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/7TnkqfX84gI-unlocking-developer-productivity-across-cpu-gpu))

## Transcript

**[00:00](https://www.youtube.com/watch?v=7TnkqfX84gI&t=0s)** [upbeat music] All right. Good morning, everyone. I'm here to talk to you about Modular and accelerating the pace of AI.

**[00:19](https://www.youtube.com/watch?v=7TnkqfX84gI&t=19s)** Uh, you know what gen AI is. I'm not gonna tell you all about this. Let me tell you one of the things I think is really cool about it, and very different than certain other technologies, is that it's super easy to deploy.

**[00:30](https://www.youtube.com/watch?v=7TnkqfX84gI&t=30s)** There's lots of great endpoints out there. There's a lot of good implementations, a lot of ways to make it super easy to build a prototype and get, get going very quickly.

**[00:39](https://www.youtube.com/watch?v=7TnkqfX84gI&t=39s)** But despite all the availability of all these different endpoints, sometimes you do have other needs. Sometimes you might wanna go, you know, and control your data instead of sending your data to somebody else.

**[00:51](https://www.youtube.com/watch?v=7TnkqfX84gI&t=51s)** Sometimes you might wanna integrate it into your own security 'cause you're-- got your critical company data in your model and you don't wanna fine-tune it somewhere else. Sometimes you wanna customize the model.

**[01:00](https://www.youtube.com/watch?v=7TnkqfX84gI&t=60s)** Like, there's research happening all the time, right? A lot of things in building proprietary m-models that work best for your use cases, uh, can make your applications even better.

**[01:09](https://www.youtube.com/watch?v=7TnkqfX84gI&t=69s)** And of course, the inference endpoints are expensive, and so sometimes you wanna save money. Sometimes there's hardware out there that's really interesting, and you wanna explore out from the, the mainstream, and you wanna go do this.

**[01:21](https://www.youtube.com/watch?v=7TnkqfX84gI&t=81s)** And if you care about any of these things, what you need to do is you need to go beyond the endpoint.

**[01:27](https://www.youtube.com/watch?v=7TnkqfX84gI&t=87s)** And so how do you do that? Well, if you have-- many of you have explored this, I'm sure. The answer has shifted. It used to be that we had things like PyTorch and TensorFlow and Caffe and things like this, but as inference became more important, the world shifted.

**[01:41](https://www.youtube.com/watch?v=7TnkqfX84gI&t=101s)** First we got ONNX, TensorRT, things like this. And today we have an explosion of these different frameworks, some of which are specific to one model. And that's cool if you care about that one model, but if you have many different things you wanna deploy and you wanna work with, it's very frustrating to have to switch between all,

**[01:57](https://www.youtube.com/watch?v=7TnkqfX84gI&t=117s)** all these different technologies. And of course, it's not just the model. You all know there's this gigantic array of different technologies that get used to build real-world things in production.

**[02:07](https://www.youtube.com/watch?v=7TnkqfX84gI&t=127s)** And of course, no-none of these are really actually designed for gen AI.

**[02:11](https://www.youtube.com/watch?v=7TnkqfX84gI&t=131s)** So my, my, my concern about this, my, my objection to the status quo is that this fragmentation slows down getting the, the research and the in-in-innovations coming into gen AI into your products.

**[02:22](https://www.youtube.com/watch?v=7TnkqfX84gI&t=142s)** And I think we've seen so many of these demos. Last year was really the year of the gen AI demo. But still, we're struggling to get gen AI into products in an economical and, and, uh, good way.

**[02:33](https://www.youtube.com/watch?v=7TnkqfX84gI&t=153s)** And so whose fault is it? Well, m- is it our fault? Like, many of you are AI engineers. If you're not, let's sympathize with the plight of the AI engineer because y'all, these folks that are building this have new models and optimizations coming out every week, right?

**[02:52](https://www.youtube.com/watch?v=7TnkqfX84gI&t=172s)** Every product needs to be enhanced with gen AI. This is not, like, one thing. We're getting dumped on, and there's so much to do, and we can't even keep up.

**[02:58](https://www.youtube.com/watch?v=7TnkqfX84gI&t=178s)** There's no time to deal with new hardware and all the other exciting new features. And of course, once you get something that actually works, the costs end up making it very difficult to scale these things because getting, getting things into production means suddenly you're paying on a per unit basis.

**[03:13](https://www.youtube.com/watch?v=7TnkqfX84gI&t=193s)** So it's not the AI engineer's fault. We should look at the concerns and look at the challenges faced here. And so I think that we need a new, new approach, right?

**[03:21](https://www.youtube.com/watch?v=7TnkqfX84gI&t=201s)** We've learned so much. Let's look at what we need to do. How do we solve and improve the world here? This is what Modular is about. And so I'll give you a quick intro of what we're doing and kind of our approach on this.

**[03:33](https://www.youtube.com/watch?v=7TnkqfX84gI&t=213s)** First of all, who are we? Modular is a fairly young company. We've been around for a couple of years. Um, we, we have brought together some of the world's experts that built all of these things.

**[03:43](https://www.youtube.com/watch?v=7TnkqfX84gI&t=223s)** And so we've built TensorFlow and PyTorch. We built compilers like LLVM and MLIR and XLA and all, all of these different things. And so what, what I can say about that is that we learned a lot, and I apologize [laughs] because we know why it is so frustrating to use all these things.

**[04:01](https://www.youtube.com/watch?v=7TnkqfX84gI&t=241s)** But, but really it's-- it was a, you know, the world looked very different five years ago. Gen AI didn't exist. It's, it's understandable. We, we tried really hard, but, but we have learned.

**[04:11](https://www.youtube.com/watch?v=7TnkqfX84gI&t=251s)** And so what our goal is, is to make it so you can own your AI, you can own your data, you can control your product, you can deploy where you want to.

**[04:20](https://www.youtube.com/watch?v=7TnkqfX84gI&t=260s)** You can do this and it-- make it much easier than the current systems work today. And so how? Well, what we're doing is really going back to the basics.

**[04:31](https://www.youtube.com/watch?v=7TnkqfX84gI&t=271s)** We're gonna-- we're bringing together the best in class technologies into one stack, not one solution per model.

**[04:38](https://www.youtube.com/watch?v=7TnkqfX84gI&t=278s)** Our goal is to lift Python developers, PyTorch users. This is where the entire industry is, and so we wanna work with existing people. We're not trying to like say, "Hey, ditch everything you know and try something new."

**[04:50](https://www.youtube.com/watch?v=7TnkqfX84gI&t=290s)** We wanna gradually teach and give folks new tools so they can be superpowers, so they can have superpowers. And finally, uh, so I spent a lot of time at Apple.

**[04:59](https://www.youtube.com/watch?v=7TnkqfX84gI&t=299s)** Like, I want things to just work. Like, you wanna build on top of infrastructure. You do not wanna have to be experts in the infrastructure. And this is the way all of this stuff should work, and unfortunately, it's just not the case today in AI.

**[05:10](https://www.youtube.com/watch?v=7TnkqfX84gI&t=310s)** And so at Modular, we're building this technology called MAX. I'll explain super fast what this is. Um, MAX is two things. One is an AI framework, which I'll spend a bunch of time about.

**[05:22](https://www.youtube.com/watch?v=7TnkqfX84gI&t=322s)** Uh, the AI framework is free, widely available. We'll talk about it today. The other is our managed services. This is how Modular makes money, very traditional. We're not gonna spend a lot of time talking about that today.

**[05:33](https://www.youtube.com/watch?v=7TnkqfX84gI&t=333s)** And so if you dive into this AI framework, well, it's... We see it as two things. It's the best way to deploy PyTorch. It's also the best way to do gen AI.

**[05:43](https://www.youtube.com/watch?v=7TnkqfX84gI&t=343s)** And both halves of this are really important. And MAX is currently very focused on inference. And so these are areas where, uh, PyTorch is challenging at times. This is where gen AI is driving us crazy with cost and complexity.

**[05:57](https://www.youtube.com/watch?v=7TnkqfX84gI&t=357s)** And so really focusing on this problem is something that we are, uh, we're all about.

**[06:02](https://www.youtube.com/watch?v=7TnkqfX84gI&t=362s)** The other thing, as I said before, is Python. So we natively speak Python. That is where the entire world is. We also have other options, including C++, which we'll talk about later.

**[06:12](https://www.youtube.com/watch?v=7TnkqfX84gI&t=372s)** So how do we approach this? Well, as I said, we work with PyTorch out of the box. You can bring your models, your model works. We can talk to the v- wide array of PyTorchy things like ONNX and, uh, TorchScript and torch.compile and, like, all this stuff, and so you can pick your path and, and that's all

**[06:27](https://www.youtube.com/watch?v=7TnkqfX84gI&t=387s)** good. Uh, if you wanna go deeper, you can use native APIs. Native APIs are great if you w- if you speak the language of KV caches and paged attention and things like this, and you care about pushing the state-of-the-art of LLM and other gen AI techniques.

**[06:40](https://www.youtube.com/watch?v=7TnkqfX84gI&t=400s)** That's very cool. And also, um, MAX is very different in that it r- really rebuilds a ton of the stack, which I don't have time to talk about. But, um, we do not build on top of cuDNN and the, the NVIDIA libraries and on top of the Intel libraries.

**[06:56](https://www.youtube.com/watch?v=7TnkqfX84gI&t=416s)** We replace all that with a single consistent stack, which is really different approach, and I'll talk about what that means later. And so what you get is you get a whole bunch of technology that you don't have to worry about.

**[07:07](https://www.youtube.com/watch?v=7TnkqfX84gI&t=427s)** And so again, as a next-generation technology, you get a lot of fancy compiler technologies, runtimes, high-performance kernels, like, all this stuff, uh, in the box, and you don't have to worry about it, which is really the point.

**[07:20](https://www.youtube.com/watch?v=7TnkqfX84gI&t=440s)** Now why would you use MAX? So it's, it's a AI framework. You have one, right? W- And so there are lots of different reasons why people might want to use an alternative thing.

**[07:30](https://www.youtube.com/watch?v=7TnkqfX84gI&t=450s)** Um, for example, developer velocity, your team being more productive. That's actually incredibly important, particularly if you're pushing state-of-the-art. But it's also very hard to quantify. And so I'll do the same thing that, you know, kind of people generally do, is go and talk about the quantifiable thing, which is performance.

**[07:46](https://www.youtube.com/watch?v=7TnkqfX84gI&t=466s)** And so I'll give you one example of this. Um, we just shipped a release that has our INT4, int six K fancy quantization approach. Um, this is actually five X faster than llama.cpp.

**[08:00](https://www.youtube.com/watch?v=7TnkqfX84gI&t=480s)** And so if you're using llama.cpp today on, in cloud CPUs, this is actually a pretty big deal, and five X can have a pretty big impact on, um, you know, the actual perceived latency of your product and performance and cost characteristics.

**[08:15](https://www.youtube.com/watch?v=7TnkqfX84gI&t=495s)** And the way this is possible is, again, this combination of really crazy compiler and technology and other stuff underneath the covers. But the fact that you don't have to care about that is actually pretty nice.

**[08:27](https://www.youtube.com/watch?v=7TnkqfX84gI&t=507s)** It's also pretty nice that this isn't just one model. This is... [chuckles] You know, we have this make it easy to do INT4 technology, and then we demonstrate it with a model that people are very familiar with.

**[08:38](https://www.youtube.com/watch?v=7TnkqfX84gI&t=518s)** And so if you care about this kind of stuff, this is, this is actually pretty interesting, and it's a next-generation approach to a lot of the things that are very familiar, but it's also done in a generalizable way.

**[08:48](https://www.youtube.com/watch?v=7TnkqfX84gI&t=528s)** Now, CPUs are cool, and so, I mean, so far we've been talking about CPUs, but GPUs are also cool. And [chuckles] what I would say and what I've seen is that the, uh, uh, CPUs and AI are, are kind of well understood, but GPUs are where most of the pain is.

**[09:03](https://www.youtube.com/watch?v=7TnkqfX84gI&t=543s)** And so I'll talk just a little bit about our approach on this.

**[09:07](https://www.youtube.com/watch?v=7TnkqfX84gI&t=547s)** And so first, before I tell you what we're doing, let me tell you our dream. And this is, this is not a small ambition. This is kind of a crazy dream.

**[09:17](https://www.youtube.com/watch?v=7TnkqfX84gI&t=557s)** Imagine a world where you can program a GPU as easily as you can program a CPU in Python.

**[09:25](https://www.youtube.com/watch?v=7TnkqfX84gI&t=565s)** Okay. Not C++, in Python. That, that, that, that is, that, that is a very different thing than the world is today.

**[09:34](https://www.youtube.com/watch?v=7TnkqfX84gI&t=574s)** Imagine a world in which you can actually get better utilization from the GPUs you're already paying for. I don't know your workload, but you're probably somewhere between thirty percent, maybe fifty percent utilization, which means you're paying for, like, two to three times the amount of GPU that you should be, right?

**[09:49](https://www.youtube.com/watch?v=7TnkqfX84gI&t=589s)** And that, that is understandable given the technology today, but that's not great for lots of obvious reasons. Imagine a world where you have the full power of CUDA. So you don't have to say there's a powerful thing and there's an easy-to-use thing.

**[10:05](https://www.youtube.com/watch?v=7TnkqfX84gI&t=605s)** You can have one technology stack that scales.

**[10:08](https://www.youtube.com/watch?v=7TnkqfX84gI&t=608s)** Well, this is something that is really hard. [chuckles] This is something where, you know, NVIDIA has a lot of very good software people, and they've been working on this for fifteen years.

**[10:16](https://www.youtube.com/watch?v=7TnkqfX84gI&t=616s)** Um, but I don't know about you, I don't run fifteen-year software on my cell phone. Like, it doesn't [chuckles] run BlackBerry software either. And I think that it's time to really rethink this technology stack and push the world forward, and that's what we're trying to do.

**[10:29](https://www.youtube.com/watch?v=7TnkqfX84gI&t=629s)** And so how does it work? Well, you know, it's just like PyTorch. You use one line of code and switch out CPU to GPU.

**[10:36](https://www.youtube.com/watch?v=7TnkqfX84gI&t=636s)** Ha ha. We've all seen this, right? This, this doesn't say anything. I actually hate this kind of a, a demo, um, because the way this is usually implemented is by having a big fork at the top of two completely different technology stacks.

**[10:49](https://www.youtube.com/watch?v=7TnkqfX84gI&t=649s)** One built on top of Intel MKL, one built on top of CUDA. And so as a consequence, nothing actually works the same except for the, the thing on the slide.

**[10:58](https://www.youtube.com/watch?v=7TnkqfX84gI&t=658s)** And so what Modular's done here is we've gone down and said, "Let's replace that entire layer of technology. Let's replace the matrix multiplications. Let's replace the fused attention layers.

**[11:08](https://www.youtube.com/watch?v=7TnkqfX84gI&t=668s)** Let's replace the graph thingies. Let's replace all this kind of stuff and make it work super easily, super predictably, and let's make it all stitch together." And yeah, it looks fine on a slide, but the slide is missing the point.

**[11:21](https://www.youtube.com/watch?v=7TnkqfX84gI&t=681s)** So if you are an advanced developer, and so many of you don't wanna know about this, and that's cool. If you are an advanced developer, like I said, you get the full power of CUDA.

**[11:30](https://www.youtube.com/watch?v=7TnkqfX84gI&t=690s)** And so if you want, you can go write custom kernels directly against MAX, and that's, that's great. And for advanced developers, which I'm not gonna dive too deeply into, it's way easier to use than things like the, uh, Triton language and things like this, and it has good developer tools and it has all the things that you'd

**[11:48](https://www.youtube.com/watch?v=7TnkqfX84gI&t=708s)** expect from a world-class implementation of GPU programming technology. Um, for people who don't wanna write kernels, you also get a very fancy auto-fusing compiler and things like this. And so you get good performance for the normal cases without having to write the hand-fused kernels, which is, again, a major usability improvement Now, you know, it's cool, like,

**[12:08](https://www.youtube.com/watch?v=7TnkqfX84gI&t=728s)** there's a lot of, lot of things out there that promise to be easy, but what about performance, right? A lot of the reason to use a GPU in the first place is about performance.

**[12:17](https://www.youtube.com/watch?v=7TnkqfX84gI&t=737s)** And so one of the things I think is pretty cool, and one of the things that's very important to Modular, is that we're not comparing against those standards. We're comparing against the vendor's best.

**[12:26](https://www.youtube.com/watch?v=7TnkqfX84gI&t=746s)** In this case, NVIDIA, they're experts in their architecture. And so if you go look at, again, there's a million ways to measure things, a micro benchmark. Go look at the core operation within a neural network, matrix multiplication.

**[12:41](https://www.youtube.com/watch?v=7TnkqfX84gI&t=761s)** This is the most important thing for a wide variety of workloads, and again, one set of data. But we compare against cuBLAS, the hard-coded thing, and then also against CUTLASS, the more programmable C++y thing.

**[12:55](https://www.youtube.com/watch?v=7TnkqfX84gI&t=775s)** And so, MAX is, uh, meeting and beating both of these, you know, by just a little bit. I mean, it's... You know, it depends on your bar, and data's complicated.

**[13:04](https://www.youtube.com/watch?v=7TnkqfX84gI&t=784s)** But you know, if you're winning by 30%, 30% is actually a pretty big deal given the amount of cost, the amount of complexity, the amount of effort that goes into these kinds of things.

**[13:14](https://www.youtube.com/watch?v=7TnkqfX84gI&t=794s)** And so I've talked a lot about the what, but I haven't talked about the how. And so the how is actually a very important part of this, and I'll just give you a sample on this.

**[13:23](https://www.youtube.com/watch?v=7TnkqfX84gI&t=803s)** So we are crazy enough that we [laughs] decided to go rebuild the world's first AI stack from the bottom up for gen AI. And as part of doing that, what we realized is we had to go even deeper, and so we built a programming language.

**[13:38](https://www.youtube.com/watch?v=7TnkqfX84gI&t=818s)** We have a new programming language that's called Mojo. And so the thing about Mojo is, if you don't wanna know about Mojo, you don't have to use Mojo. [laughs] You can just use MAX, it's fine.

**[13:48](https://www.youtube.com/watch?v=7TnkqfX84gI&t=828s)** But we had to build Mojo in order to build MAX. And I'll tell you just a couple of things about this. Our goal is that Mojo's the best way to extend Python,

**[13:58](https://www.youtube.com/watch?v=7TnkqfX84gI&t=838s)** and that means that you can get out of C, C++ and Rust. And so what is it as a programming language? It's a full-- It's Pythonic, so it looks like Python.

**[14:06](https://www.youtube.com/watch?v=7TnkqfX84gI&t=846s)** It feels like Python. Everything you know about Python comes over, and you can not have to retrain everything, which is a really big deal. You get a full tool chain.

**[14:14](https://www.youtube.com/watch?v=7TnkqfX84gI&t=854s)** You can download it on your computer. You can use Visual Studio Code. It's open source, available on Linux, Mac, Windows. Two hundred thousand people, twenty thousand people in Discord.

**[14:23](https://www.youtube.com/watch?v=7TnkqfX84gI&t=863s)** It's, it's really cool. Would love for you to go check it out if you're interested in this. But what is Mojo? [laughs]

**[14:31](https://www.youtube.com/watch?v=7TnkqfX84gI&t=871s)** Like, what, what, what actually is it? Fine, there, there's a programming language thing going on. Well, what we decided is we decided that AI needs two things. It needs everything that's amazing about Python.

**[14:42](https://www.youtube.com/watch?v=7TnkqfX84gI&t=882s)** This is, in my opinion, the developers. This is the ecosystem. This is the libraries. This is the community. This is even, sorry, the package managing and, like, all the things that people are used to using already.

**[14:56](https://www.youtube.com/watch?v=7TnkqfX84gI&t=896s)** Those are the things that are great about Python. But what is not great about Python, unfortunately, is its implementation. And so what we've done is we've combined the things that are great about Python with some very fancy, highfalutin compilery stuff, MLIR, all, all this good stuff, that then allows us to build something really special.

**[15:15](https://www.youtube.com/watch?v=7TnkqfX84gI&t=915s)** And so while it looks like Python, please do forget everything you know about Python, because this is, this is a different beast.

**[15:23](https://www.youtube.com/watch?v=7TnkqfX84gI&t=923s)** And I'm not gonna give you a full hour-long presentation on Mojo, but I'll give you one example of why it's a different beast, and I'll pull it back to something many of you care about, which is performance.

**[15:32](https://www.youtube.com/watch?v=7TnkqfX84gI&t=932s)** And all what I'll say is that Mojo's fast.

**[15:35](https://www.youtube.com/watch?v=7TnkqfX84gI&t=935s)** How fast? Well, it depends. Like, this isn't a s- slightly faster Python. This is a working back from the speed of light of hardware kind of system. And so many people out there have found that it's a thou- a hundred times to a thousand times faster.

**[15:47](https://www.youtube.com/watch?v=7TnkqfX84gI&t=947s)** In crazy cases, it can be even, even better than that. But the speed is not the point. The point is what it means. And so in Python, for example, you should never write a for loop. [laughs]

**[16:00](https://www.youtube.com/watch?v=7TnkqfX84gI&t=960s)** Python is not designed for writing for loops if you care about performance, at least. In Mojo, you can go write, uh, code that does arbitrary things. This is an example pulled from our Llama 3, written in Mojo, that does tokenization using a standard algorithm.

**[16:15](https://www.youtube.com/watch?v=7TnkqfX84gI&t=975s)** It's chasing linked lists, has if statements, for loops. Like, it's just normal code, and it's Python. I mean, it feels like Python, and that, that is really the point.

**[16:23](https://www.youtube.com/watch?v=7TnkqfX84gI&t=983s)** And so for you, the benefit of Mojo is, first of all, you can ignore it if you don't wanna care about it. But if you do, you don't have to learn C, C++.

**[16:32](https://www.youtube.com/watch?v=7TnkqfX84gI&t=992s)** You have lower cost by default versus Python because performance is cost. It means that as a researcher, if you use this, you can actually have full stack hackability. And if you're a manager, it means that you don't have to have people that know Rust on your team, and C++, and things like this.

**[16:48](https://www.youtube.com/watch?v=7TnkqfX84gI&t=1008s)** You can have a much more coherent engineering structure where you're able to scale into the problem no matter where it is. And so if you wanna see something super polarizing, go check the Modular blog, and we'll explain how it's actually faster than Rust, which many people consider to be the gold standard, even though it's, again, a fifteen-year-old

**[17:03](https://www.youtube.com/watch?v=7TnkqfX84gI&t=1023s)** language. So I have to wrap things up. They'll get mad at me if I go over. Um, the, the, the thing that I, I'm here to say is that many of you may want to go beyond the AP- the API, and they're fantastic.

**[17:15](https://www.youtube.com/watch?v=7TnkqfX84gI&t=1035s)** There's amazing technology out there. I'm very excited about them too. But if you care about control over your data, you want to integrate into your, your security, you want customization, you wanna save money, you want portability across hardware, then you need to get onto something else.

**[17:28](https://www.youtube.com/watch?v=7TnkqfX84gI&t=1048s)** And so if you're interested in these things, then MAX can be very interesting to you. MAX is free. You can download it today. It's, it's totally available. Go nuts.

**[17:37](https://www.youtube.com/watch?v=7TnkqfX84gI&t=1057s)** Uh, we didn't talk about production or deployment or things like this, but if you wanna do that, we can also help. We support production deployment on Kubernetes, SageMaker, and we can make it super easy for you.

**[17:47](https://www.youtube.com/watch?v=7TnkqfX84gI&t=1067s)** Our GPU support, like I said, is actually really hard. We're working really hard on this. We wanna do this right, and so it'll launch officially in September. If you join our Discord, you can get early access, and we'd be very happy to work with you ahead of that too.

**[18:01](https://www.youtube.com/watch?v=7TnkqfX84gI&t=1081s)** Uh, we're cranking out new stuff all the time. And so if you are interested in learning more, you can check out modular.com, find us on GitHub, a lot of this is open source, and join our Discord.

**[18:12](https://www.youtube.com/watch?v=7TnkqfX84gI&t=1092s)** Thank you, everyone. [upbeat music]
