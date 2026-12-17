---
title: "How Transformers Finally Ate Vision – Isaac Robinson, Roboflow"
video_id: "VhfAVA3BG2I"
url: "https://www.youtube.com/watch?v=VhfAVA3BG2I"
upload_date: "2026-05-08"
date_precision: "exact"
duration: "17:05"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2412
---

# How Transformers Finally Ate Vision – Isaac Robinson, Roboflow

[Watch on YouTube](https://www.youtube.com/watch?v=VhfAVA3BG2I) · uploaded 2026-05-08 · 17:05 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/VhfAVA3BG2I-transformers-finally-ate-vision))

## Transcript

**[00:00](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=0s)** [upbeat music] Hi, I'm Isaac Robinson.

**[00:15](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=15s)** I'm the research lead [REDACTED:username], and I'm here to talk to you today about how transformers finally ate vision.

**[00:23](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=23s)** Uh, so I'm gonna start off with a brief summary of the competition, then we're gonna go through an overview of the evolution of the transformer,

**[00:35](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=35s)** why that ended up winning out, some consequences of that, and what's next.

**[00:40](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=40s)** So where we started, convolutional neural networks. I'm sure everyone here is aware of how these work, but just to summarize, [chuckles]

**[00:48](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=48s)** they have excellent inductive bias motivated by looking at how the eye works. So you have a, a filter that you convolve against your image, and you have activations that light up the same way regardless of where in the image the thing is happening.

**[01:05](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=65s)** Great inductive bias. A person in an image is a person regardless of whether they're in the upper left or the bottom right. And you-- we build these, uh, interesting hierarchical structures out of these ResNets, et cetera.

**[01:17](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=77s)** This is how we've done vision for a very long time.

**[01:21](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=81s)** Then comes the transformer. Again, I'm sure everyone is aware of how a transformer works, but just to summarize, we, uh, have a just a set of tokens. We run a set-to-set operation.

**[01:34](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=94s)** So there's no inductive bias. This is just an N squared transformation. We inject the inductive biases into the transformer. So for example, a classical, uh, autoregressive transformer, we add a causal mask to the attention matris- matrix, and that gives us a sequential modeling.

**[01:53](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=113s)** Uh, for vision, we have a vision transformer,

**[02:01](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=121s)** and this is very complicated. A lot of engineering went into this. We take our image, we split it into, uh, patches. Sixteen by sixteen was the original.

**[02:14](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=134s)** And we add a learned positional encoding, and then we throw that into a transformer,

**[02:21](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=141s)** and that's it. So transformer is N squared set to set. We've got patches in our image. This is, uh... We've got,

**[02:34](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=154s)** uh, N over sixteen patches for the side length N, and we end up actually with N to the fourth power with the resolution, uh, compute scaling. So we have no inductive bias.

**[02:45](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=165s)** The thing that is in the upper left could have a totally different activation pattern if it's in the bottom right.

**[02:53](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=173s)** And so the question naturally arises: which is better? The high inductive bias N squared convolutional network or the no inductive bias N to the fourth power ViT?

**[03:03](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=183s)** So as everyone would expect, it's the ViT.

**[03:09](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=189s)** So how is this possible? And I'm, I'm going to make the argument that it is because of massive ViT-specific pre-training,

**[03:19](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=199s)** and then we get to borrow a lot of speedups and infrastructure from the fact that LLMs are blowing up.

**[03:27](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=207s)** So to trace this evolution, we're gonna talk about-- We, we just talked about the introduction of the ViT, then how it-- how people tried to say, "Okay, well this, this cannot possibly be the best thing that we can do.

**[03:40](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=220s)** How do we make this better?" So we go to Swin, then back to, uh, a convolutional-based network, ConvNeXt, then to Hiera, um, which I think is a, kind of a-- ha-has some really, really beautiful takeaways.

**[03:54](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=234s)** And then as always happens with machine learning, we come back, bitter lesson, to the simple thing that scales well: the ViT.

**[04:05](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=245s)** So, uh, first we're gonna start with Swin.

**[04:10](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=250s)** So we have this Patchify operation, and we take our, uh, our patches and we split them. Instead of doing global attention across all the patches at once, we just say, "Okay, we're gonna do at- attention in this window."

**[04:24](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=264s)** If we just keep doing attention in this window though, the, the, uh, tokens will not be able to interact with each other. So these two will never see each other.

**[04:33](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=273s)** And so the next layer, in fact, we shift the window a little bit. So we've got these back and forth overlapping windows, and this looks very, very similar to what I described with the convolution.

**[04:43](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=283s)** Yeah, so we've got this, uh, similar-looking operation that is happening on these sections of the image and, uh, then we end up with like overlap between the filters, the locations that they get applied on, and this is how we proceed.

**[04:58](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=298s)** And this actually gets us down to N squared if your window size is independent of your resolution, and it adds a locality inductive bias following the convolutional net.

**[05:08](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=308s)** So that, that seems logical. That makes sense. Um,

**[05:14](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=314s)** then we go to the, uh... Someone said, [chuckles] "Okay, look, there's this transformer operation that has no inherent relationship with vision. Let's go back to the convolutional network. Let's take all the learnings that we've had from the vision transformers and just spit them into a convolution network and see what happens."

**[05:32](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=332s)** So ConvNeXt says, "Okay, we're gonna do a Patchify operation." We're gonna do a, a-- I think it was a...

**[05:38](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=338s)** It was a four-by-four patch instead of a sixteen-by-sixteen patch. And we're gonna say our ViT was, as all transformers, a self-attention, feed forward, self-attention, feed forward, et cetera.

**[05:53](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=353s)** And that self-attention is mixing your spatial information. Okay? So for the convolutional network, what if we just say, "Okay, we're gonna have the convolution mix the spatial information. We're gonna do the same pattern."

**[06:05](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=365s)** Uh, mixer- Feed forward, mixer feed forward onwards. And we're gonna borrow the same hierarchical structure that everyone has been using for these convolution networks,

**[06:15](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=375s)** and, uh, also throw in LayerNorm and a couple other innovations, and that's it. We're gonna try that. Turns out that beats ViT and Swin when you apply it on the, uh, standard ImageNet reference.

**[06:30](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=390s)** That's great. Finally, we have something that makes a little bit of sense.

**[06:35](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=395s)** Um, turns out that's not super fast. So someone, uh, Meta decided, okay, what, what are, what are the actual important things here? The Conv, ConvNeXt has a bunch of these beautiful inductive biases.

**[06:50](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=410s)** It's following this formula that we got from the transformer.

**[06:55](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=415s)** Let's look at what those inductive biases are actually useful for. So we're gonna take a really, really good inductively biased transformer model. We're gonna strip out the biases one at a time.

**[07:06](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=426s)** We're gonna get a speed up because we don't have all this specialized equipment anymore for the inductive bias, and we're gonna use pre-training to learn the bias instead. So this is, I think, a really, really great example of the balance between pre-training and inherent inductive bias, which ends up being how transformers ultimately win out.

**[07:25](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=445s)** Here we're using, uh, uh, MAE, masked autoencoder. Um, for those of you who are not familiar, you take your image, you take your patches, you drop a bunch of the patches, and you ask the, the model to reconstruct what would've been in the patches just based on the context.

**[07:44](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=464s)** Very, very similar to BERT for those of you who come from the language space. Uh, you do this at scale, and it turns out the model actually learns back the inductive biases.

**[07:55](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=475s)** But you can't actually apply MAE to a convolutional network. How do you drop out a patch when you're doing this convolution that's invariant across patches? So it's a ViT specific, uh, pre-training technique that adds inductive bias that would otherwise be missing from the structure.

**[08:14](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=494s)** Um, so that's great. That's super interesting. That, that works nicely.

**[08:20](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=500s)** Turns out it doesn't-- You can take that to an extreme and you throw in DINOv2, DINOv3, these really,

**[08:29](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=509s)** again, ViT specific pre-training techniques, and you at the end of it don't just have these inductive biases towards how to process an image, you actually have really, really, really fit, uh, rich feature maps out of the box.

**[08:43](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=523s)** So for example, this is a PCA decomposition of the feature maps produced by a DINOv3 pre-trained ViT, and we see that the paws of the cat have different colors, and that it's tracing the paws correctly for each of the different cats.

**[08:59](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=539s)** The satellite imagery is decomposed in a way that is semantically meaningful. And, uh, in fact, the self-supervised learning objective is, is catching up with the best that we have from supervised learning, and this is via linear probe.

**[09:12](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=552s)** So you have your frozen features. You're just probing into them. You're not training anything specifically on your data, except for that linear projection at the end,

**[09:21](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=561s)** and you're getting very, very, very close to the best that we know how to do with self su- with, uh, fully supervised learning.

**[09:29](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=569s)** Okay, but what about the speed issue? This is still N to the fourth power.

**[09:33](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=573s)** Uh, it turns out that people are-- care a lot about attention. So in the LLM world, we start introducing these tools, uh, FlashAttention, the biggest one, and, uh, Hiera explicitly showed a speed up for the same accuracy versus ViT.

**[09:54](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=594s)** But they have a note in their paper where they, where they say, "Okay, we see the speed up,

**[10:01](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=601s)** and we're not gonna measure with FlashAttention." [audience laughing] So then you add back in FlashAttention, suddenly it doesn't really matter. You've got- You're back to this very silly Ns- N to the fourth power thing that benefits from this ViT specific pre-training method, and that's it.

**[10:19](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=619s)** We're, uh, we've kind of-- We're, we're-- we've kind of won.

**[10:26](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=626s)** So this is a talk about th- uh, this is a, an evolution of the backbones, how it is, how it is that the N to the fourth thing ended up beating out everyone that tried to beat it.

**[10:38](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=638s)** What does this mean in practice and application? So SAM is a very famous series of models.

**[10:47](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=647s)** Again, if I- I don't know where people come from, but SAM was, uh, w- from my perspective, one of the most important, uh, foundation model series in vision, period.

**[10:59](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=659s)** And we actually see the same pattern. So SAM to MobileSAM to SAM2 to SAM3. If you look at the backbones that are underlying it, it's a ViT trained with MAE.

**[11:10](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=670s)** Then someone says, "Okay, well, surely this cannot be the best that we can do." So they, uh, MobileSAM actually uses a specialized convolutional transformer hybrid, uh, called TinyViT and replaces the, the ViT backbone.

**[11:23](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=683s)** And then SAM2 actually uses Hiera with, uh, this MAE pre-training, and then SAM3 just gives up on the architecture ablation and just says, "Okay, well, we've got this massively pre-trained backbone.

**[11:37](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=697s)** Let's just stick it in. That's the best that we can do."

**[11:41](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=701s)** Um, so that's all good and fine, but where does that actually leave us? Um,

**[11:50](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=710s)** this is really expensive if we're relying on these huge pre-training strategies in order to recover the performance that is lost due to the fact that our architecture is not biased towards the subject at all.

**[12:02](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=722s)** Uh, that means we have to spend a huge amount of money every time we wanna do a deployment.

**[12:07](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=727s)** So no deployment flexibility means that we have these one size fits all models. So SAM3 Is this very, very powerful thing, but is also 800 million parameters. It takes 300 milliseconds to run on a T4 GPU.

**[12:23](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=743s)** It's not actually usable in a lot of cases, uh, especially because Vision historically has been focused on these very low power edge devices, these, uh, resco- resource constrained deployment scenarios.

**[12:36](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=756s)** So, uh, [REDACTED:username], what we have done is we've attempted to say,

**[12:44](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=764s)** how do we actually take these fixed foundation models and transform them into something that has flexibility? So we introduced a data set, RF100-VL, that measures how well, uh, uh, foundation models transfer to downstream diverse tasks with respect to object detection, which is one of the

**[13:09](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=789s)** canonical vision-centric tasks. And we see about a 40x speed up for the same s- accuracy versus fine-tuning SAM3. Uh, and for merely a 15x speed up, we get a, a meaningful improvement.

**[13:27](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=807s)** Um, so this combination of this huge advancement in foundation model pre-training and these strong deployment methods, combined with, uh,

**[13:40](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=820s)** an actual ability to deploy these in hardware constrained environments, ends up being the, uh, final nail in the coffin for these classical convolutional based methods. Uh, these-- At the time of our publication of RF-DETR, these were the best convolutional--

**[14:00](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=840s)** uh, th- these were the best real-time instance segmentation models, and we, uh, we, we, we, we outperformed them in a, in a meaningful way. Uh [laughs]

**[14:10](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=850s)** Maybe. [laughs]

**[14:12](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=852s)** Um, and so this is-- All those models on that line use actually the same foundation model. We just modify the foundation model using neural architecture search, such that we generate an entire family of, uh, high-performance models in, in one go.

**[14:31](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=871s)** To do this, we actually introduce a bunch of, uh, flexible knobs. All of these are drop-in compatible with the existing foundation model infrastructure. And by mixing and matching them in a way that is dependent on target data and target hardware, we can, uh, resolve the issue that,

**[14:52](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=892s)** uh, these foundation models do not have deployment flexibility.

**[14:57](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=897s)** Um, so massive ViT specific pre-training plus speed ups from LLMs, plus, uh, pre-training compatible neural architecture search, and, uh,

**[15:11](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=911s)** that's it. [laughs] [audience clapping] Yay.

**[15:22](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=922s)** Do we have a- architectures that support like unified video plus image plus text pre-training already? Do-- Is someone working on that?

**[15:33](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=933s)** So there are a lot of people working on like a huge amount of different combinations of things. I actually think SAM3 is a good example of that. They do- [coughs] Well, i- in terms of,

**[15:46](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=946s)** in terms of vision specific video processing, it does video processing in the-- in-- from the perspective of tracking objects through video.

**[15:55](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=955s)** Mm-hmm.

**[15:55](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=955s)** So they do massive scale pre-training. They do the Perception Encoder pre-training for their backbone, and then they do a huge amount of downstream pre-training.

**[16:04](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=964s)** Or I guess you would just call it training at that point. Um, and-

**[16:08](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=968s)** What about JEPA? Like the video-

**[16:10](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=970s)** Yeah, the video-- Yeah, JEPA and the V-JEPA, those are, uh...

**[16:15](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=975s)** I mean, yeah, those are another variety of foundation model. I think in terms of single, uh, like image centric pre-training,

**[16:23](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=983s)** JEPA doesn't seem to outperform a lot of the other ones. V-JEPA,

**[16:30](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=990s)** I haven't seen anyone use it meaningfully in a video context for downstream transfer yet, but, you know, we'll see.

**[16:39](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=999s)** Yeah.

**[16:40](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=1000s)** Yeah. Any other questions? Cool. Okay.

**[16:48](https://www.youtube.com/watch?v=VhfAVA3BG2I&t=1008s)** That's it. [audience clapping] [outro jingle]
