---
title: "From Tokens to Cells: Foundation Models for Single-Cell Biology - Akram Baharlouei, Altos Labs"
video_id: "-561cZmir5Q"
url: "https://www.youtube.com/watch?v=-561cZmir5Q"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "16:57"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2602
---

# From Tokens to Cells: Foundation Models for Single-Cell Biology - Akram Baharlouei, Altos Labs

[Watch on YouTube](https://www.youtube.com/watch?v=-561cZmir5Q) · uploaded 2026-07-19 · 16:57 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/-561cZmir5Q-from-tokens-cells-foundation-models-single-cell))

## Transcript

**[00:12](https://www.youtube.com/watch?v=-561cZmir5Q&t=12s)** Okay, let's get started. Uh, my name is Akram. I'm a machine learning engineer at Altos Labs. Altos Labs is a biotech startup, and the goal is to restore cell health and resilience through cellular rejuvenation to reverse disease and disabilities that can happen throughout the life.

**[00:32](https://www.youtube.com/watch?v=-561cZmir5Q&t=32s)** And the title of my talk is, uh, From Tokens to Cells, and this is, uh, my kind of view as someone, mm, without bio background to kind of looking into the engineering challenges of foundation models for single-cell biology.

**[00:51](https://www.youtube.com/watch?v=-561cZmir5Q&t=51s)** And what I want to talk about, first, what is single cell? Why do we care about single cell? How do, how do we measure it? What are the problems with the data, getting the data?

**[01:01](https://www.youtube.com/watch?v=-561cZmir5Q&t=61s)** And then looking at current state-of-the-art foundation models, and then some takeaways in the end.

**[01:09](https://www.youtube.com/watch?v=-561cZmir5Q&t=69s)** Uh, so what is single cell, and why do we care about it? I would like to start with my favorite example, Yamanaka factor. In two thousand and six, Shinya Yamanaka discovered four transcription factors that are for a specific type of, uh, proteins that when they were overexpressed in a cell, uh, they did it for, uh, in a

**[01:31](https://www.youtube.com/watch?v=-561cZmir5Q&t=91s)** cell, uh, which was a age-old skin cell. It could reprogram the skin cell or the skin cell to embryonic stem cell-like state. So basically from cell type skin cell old, it could reprogram it back to a young embryonic stem cell type,

**[01:53](https://www.youtube.com/watch?v=-561cZmir5Q&t=113s)** uh, type. And this was a breakthrough for biology, and then got him Nobel Prize later in two thousand twelve, uh, because of the application and the new chapters, possibilities for medicine, from regenerative medicine for, like, to be able to kind of regenerate tissues or organs, uh, when we can, like, reprogram a specific cell to any cell that

**[02:18](https://www.youtube.com/watch?v=-561cZmir5Q&t=138s)** we want to partial reprogramming and aging application. For partial reprogramming specifically is that we can also turn out that we can also only change the age of the cell.

**[02:29](https://www.youtube.com/watch?v=-561cZmir5Q&t=149s)** We don't have to change the type. So by changing the age of the cell, the goal is, the hope is we can restore some of youthful function that we lose throughout life as we age, and then kind of like having this as a medicine, maybe like an mRNA medicine, you know, for curing a disease that we, we,

**[02:49](https://www.youtube.com/watch?v=-561cZmir5Q&t=169s)** we encounter as we age. And that's, uh, one example. And then I think this year, two thousand twenty-six, we got the first type of reprogramming medicine. I think it's OSK, and, uh, it's going to be tested in a human.

**[03:07](https://www.youtube.com/watch?v=-561cZmir5Q&t=187s)** So it took kind of like twenty, twenty years.

**[03:11](https://www.youtube.com/watch?v=-561cZmir5Q&t=191s)** And, uh, and the reason, the other reason is that why we want to study, uh, a single cell is that we would like to model, to have this unified holistic view of single cell, to be able to model cell, and from there, hopefully, we can model tissue and organ and then the entire human.

**[03:31](https://www.youtube.com/watch?v=-561cZmir5Q&t=211s)** And there are, like, projects like Human Cell Atlas that actually started this effort, this initiative, and then they, like, you know, they have, they have mapped every single cell inside human.

**[03:44](https://www.youtube.com/watch?v=-561cZmir5Q&t=224s)** And the goal ultimately is something like we maybe for, uh, ultimately some, after some long time we can actually, like, actually model, uh, like, mo-model human body or there are terminologies like virtual cell, virtual tissue, virtual human, digital twins.

**[04:02](https://www.youtube.com/watch?v=-561cZmir5Q&t=242s)** They're all saying the same thing that the more we can model this, uh, living organisms,

**[04:10](https://www.youtube.com/watch?v=-561cZmir5Q&t=250s)** the better we are in understanding our body and then how

**[04:14](https://www.youtube.com/watch?v=-561cZmir5Q&t=254s)** we can treat a medicine, we can develop drugs.

**[04:19](https://www.youtube.com/watch?v=-561cZmir5Q&t=259s)** And, uh, the, the other, uh, uh, um, the other problem is that, so we, you know, I think for this audience, we know about Moore's Law. The compute is getting, like, double every year.

**[04:32](https://www.youtube.com/watch?v=-561cZmir5Q&t=272s)** And then we have exact opposite on drug development. Basically, the number of drugs that develop each year is kind of declining, which is surprising with all the advances in technology, in AI.

**[04:45](https://www.youtube.com/watch?v=-561cZmir5Q&t=285s)** And this is surprising to see. And then drug development is a field that failure is, you know, very normal. Maybe the acceptance ra-rate is kind of like, you know, five percent or even less.

**[04:57](https://www.youtube.com/watch?v=-561cZmir5Q&t=297s)** And, uh, when we're looking at drug development pipeline from the early, like, research and development all the way to preclinical, clinical trial and then the final, uh, stage, the whole, uh, pipeline, it could take up to ten years easily, and then it costs, it can cost billions.

**[05:16](https://www.youtube.com/watch?v=-561cZmir5Q&t=316s)** And the goal here is that with the advances of AI and also, like, with this, uh, virtual cell, virtual organ, virtual human, the goal is that we can kind of like reduce this time, improve, uh, reduce this timeline.

**[05:30](https://www.youtube.com/watch?v=-561cZmir5Q&t=330s)** And, uh, and also we're looking at the entire timeline. Let's say if we only look at like research and development, the models like, you know, protein design and stuff, we might like save like, you know, few years here, but at the end maybe it's not gonna help, uh, for the entire pipeline.

**[05:47](https://www.youtube.com/watch?v=-561cZmir5Q&t=347s)** So it's important to have innovation and a breakthrough, uh, across all pipeline.

**[05:56](https://www.youtube.com/watch?v=-561cZmir5Q&t=356s)** Now that we know single cell is im-important, how can we measure single cell? So look-looking at single, yeah, it's amazing. This is just one single cell. There is a lot going on inside that one little tiny organism.

**[06:12](https://www.youtube.com/watch?v=-561cZmir5Q&t=372s)** Uh, there are different modalities, and each modality is measure different things. Uh, from, um, genome, which is like, you know, DNA sequence and is almost, you know, same for all cells, to RNA sequence.

**[06:25](https://www.youtube.com/watch?v=-561cZmir5Q&t=385s)** RNA sequence or transcriptomic is, like, the profile of the genes that they are expressed, uh, at each time and then it, it's like a matrix. And then basically cell- it says for each cell, uh, what are the genes, what are the genes, how many genes are expressed, and then in which quantity.

**[06:44](https://www.youtube.com/watch?v=-561cZmir5Q&t=404s)** And is like 20,000. It's, it's 20,000 scale.

**[06:51](https://www.youtube.com/watch?v=-561cZmir5Q&t=411s)** And, uh, the other, uh, maybe modality is proteomics. Proteomics maybe is, like, what maybe we care about more, like, because the proteins are the one that they're doing most of the functions in our body.

**[07:03](https://www.youtube.com/watch?v=-561cZmir5Q&t=423s)** But the problem is that proteomics is, uh, very hard to measure and, you know, there are ways to measure it, but it's very low, uh, throughput. And morphology is about, like, the, uh, cell shape and structure, and there are, like, really good imaging technologies to kind of also measure, uh, to have, like, microscopic imaging from single cell.

**[07:24](https://www.youtube.com/watch?v=-561cZmir5Q&t=444s)** And, um, it's very a- also useful for a spatial, a spatial, uh, dimension, kind of like, you know, knowing the, uh, place of, like, you know, how, where a single cell is located within tissue.

**[07:39](https://www.youtube.com/watch?v=-561cZmir5Q&t=459s)** Um, so from all these modalities, maybe the one that has been used mostly for foundation model training, I would say, is RNA-seq. And the reason is that that the technology is, uh, eas- it's easier to measure, and the technology is like b- because of, like, PC, uh, PCR technologies and stuff, it's easier to scale.

**[07:59](https://www.youtube.com/watch?v=-561cZmir5Q&t=479s)** So we have, like, usually dataset for single-cell RNA in the scale of, like, tens of mil- tens of, uh, millions of cells to even, like, you know, I've heard 500 million cells and then kind of, like, even, like, there is a project, one billion cells.

**[08:13](https://www.youtube.com/watch?v=-561cZmir5Q&t=493s)** But usually what they talk about is, uh, RNA-seq. And then also, this is also a problem that if you really wanna understand biology and then starting from single cell, we really need to kind of have technological advances in other dimensions as well.

**[08:30](https://www.youtube.com/watch?v=-561cZmir5Q&t=510s)** And now having said that, let's say we got, like, you know, gathered 1 billion RNA-seq, 1 billion cells, 1 billion samples of RNA-seq ta- data. Is this good for foundation models that we can, you know, train on?

**[08:43](https://www.youtube.com/watch?v=-561cZmir5Q&t=523s)** And then the t- the problem is, uh, um, it's, it's very hard. The nature of the data is if you measure two identical cell at the, uh, they don't read the same.

**[08:54](https://www.youtube.com/watch?v=-561cZmir5Q&t=534s)** And then the problem is, uh, the problem is this is very, uh, very heterogeneous. Uh, I'll give you, give an example here that usually cells, they are living organism.

**[09:05](https://www.youtube.com/watch?v=-561cZmir5Q&t=545s)** They go through a lot of changes and cycles, like, from, like, you know, growing to, uh, kind of copying RNA to cell division. And, uh, usually some of these changes happens, like, in a burst, not like ...

**[09:21](https://www.youtube.com/watch?v=-561cZmir5Q&t=561s)** It's not something, you know, continuous. And what we are measuring with current, uh, single-cell sequencing is like a snapshot. We're taking a snapshots, uh, from, from a whole movie.

**[09:36](https://www.youtube.com/watch?v=-561cZmir5Q&t=576s)** Uh, now with that, and then also there is the biological reason that the data is very noisy, it's very heterogeneous. Also, there is, like, technical reasons that usually if you measure in different labs, different machines also, the data would be- the data wouldn't be the same.

**[09:54](https://www.youtube.com/watch?v=-561cZmir5Q&t=594s)** Now let's see how, what are ... look at some of the foundation models that we have and then see what we- they're doing with this, uh, data. Mm. And then also, like, uh, maybe a small note here that given the nature of data that is very high-dimensional, it's, like, multi-state.

**[10:10](https://www.youtube.com/watch?v=-561cZmir5Q&t=610s)** I think maybe, you know, some might argue that, uh, uh, quantum computing would be the, like, kind of like natural fit for this application. And then, yeah, we don't know, it might be true.

**[10:21](https://www.youtube.com/watch?v=-561cZmir5Q&t=621s)** Uh, but, you know, until we have quantum compute, for now we wanna see what we can get, uh, with current state-of-the-art AI.

**[10:30](https://www.youtube.com/watch?v=-561cZmir5Q&t=630s)** And now, uh, I wanna start with, like, transformer-based models, and there are been- they've been really good, like, you know, papers and models out there from the community. So starting from, like, scGPT and Geneformer.

**[10:43](https://www.youtube.com/watch?v=-561cZmir5Q&t=643s)** Uh, and what they want, they kind of like treat each, uh, cell like a sentence and, um, genes like tokens. So basically se- cell are built from genes. And what they do is, like, uh, uh, the, mm, like, you know, BERT st- a BERT-style model, like, from language that kind of, uh, masking

**[11:09](https://www.youtube.com/watch?v=-561cZmir5Q&t=669s)** some of the genes and the trying ... having the model to predict that, uh, them, pr- predict that genes, uh, that gene counts. So looking at the data is like a matrix, uh, and then for each cell, we have like, you know, we have, uh, the count of, uh, each genes.

**[11:28](https://www.youtube.com/watch?v=-561cZmir5Q&t=688s)** How many genes are, you know, how many genes are active, uh, per cell. And then it's trying to mask this to, like, um, attention, bidirectional attention across, and then kind of understand the relationship between, you know, between these genes.

**[11:45](https://www.youtube.com/watch?v=-561cZmir5Q&t=705s)** And, uh, this is how it's trained. And then, like, there are some, uh, uh, some, some, some downstream tasks that this model is used to. Uh, one is for, uh, so, like, you know, predicting cell type, kind of predicting, um, also, mm, perturbation response modeling.

**[12:06](https://www.youtube.com/watch?v=-561cZmir5Q&t=726s)** Uh, but overall, when we look into these models, what they try to do, they try to kind of get the single-cell data and then compress it in a kind of a latent vector and then do either decoding for, like, generative task or, like, classification for, uh, classif- for other task.

**[12:26](https://www.youtube.com/watch?v=-561cZmir5Q&t=746s)** And then what happens is when you, uh, compress this data, we're losing a lot of information. It doesn't preserve the, uh, it doesn't preserve the information. And then that's why when we're looking into this model, like, um, uh, these models, we see that sometimes, n- sometimes, like, uh, maybe, uh, s- uh, simple linear models are on par

**[12:49](https://www.youtube.com/watch?v=-561cZmir5Q&t=769s)** or, like, sometimes even outperforming this, uh, these, uh, models that, you know, it's like, you know, complex models with a lot of compute. It's been used to train those.

**[13:00](https://www.youtube.com/watch?v=-561cZmir5Q&t=780s)** And then also we had, like, two papers last year at NeurIPS. We did, like, co- comprehensive benchmarking on, uh, on these models. One is, uh, multimodal data for, like, imaging and RNA-seq, and the other one is for perturbation response modeling.

**[13:17](https://www.youtube.com/watch?v=-561cZmir5Q&t=797s)** So I have the links at the end of my talk. Uh, go ahead and check them out. But, like, the final, the results, uh, the, uh, what we found out was the same, uh, that also is known in the community that even though these models are very expensive to train, uh, at the end they're not performing, uh,

**[13:37](https://www.youtube.com/watch?v=-561cZmir5Q&t=817s)** as well comparing to, you know, other domain language, uh, and, and imaging.

**[13:44](https://www.youtube.com/watch?v=-561cZmir5Q&t=824s)** And this is our newer, um ... And then so transformer-based also we have, like, flow matching based models, uh, that, uh, you, you start to try to, uh, predict the distribution of the data and, uh, starting from, like, you know, Gaussian noise and then trying to, to match their distribution.

**[14:03](https://www.youtube.com/watch?v=-561cZmir5Q&t=843s)** And we have, uh, this paper, uh, we have this model Prime Flow, uh, that is available on arXiv, and it seems that these models, they seem to do better.

**[14:16](https://www.youtube.com/watch?v=-561cZmir5Q&t=856s)** There is a better comparing to trans- autoregressive based models, um, because it's tries to kind of match the distribution, predict the distribution rather than kind of, you know, understanding the da- uh, understanding the data and compressing it into, into a, uh, into, into a, a latent vector.

**[14:38](https://www.youtube.com/watch?v=-561cZmir5Q&t=878s)** Mm, and this is like, uh, some of the results that, uh, we have. So on the left, we see like Prime Flow, it's the greens, the green dots are, um, uh, ground truth label, and then we see that Prime Flow is kind of trying to match the distribution, whereas other models like CPAD are autoencoder-based.

**[14:59](https://www.youtube.com/watch?v=-561cZmir5Q&t=899s)** It's kind of like just mapping to the-- It's trying to predict the mean rather than understanding, understanding the distribution. And then we have like MMD score at the bottom.

**[15:11](https://www.youtube.com/watch?v=-561cZmir5Q&t=911s)** Uh, so yeah, that was, uh, uh, my talk. Three, uh, things to take away from this talk is that single cell is important, uh, and it's important to understand this.

**[15:22](https://www.youtube.com/watch?v=-561cZmir5Q&t=922s)** Uh, it has application for cellular rejuvenation. It's a path to like digital human, and they're helping with drug development cycle. Uh, then also we looked at, uh, uh, other-- the different modalities to measure from single cell.

**[15:38](https://www.youtube.com/watch?v=-561cZmir5Q&t=938s)** RNA sequence data is the one that maybe it's we have it more available in scale, and also it's measuring something important, gene expression profile. But at the same, uh, at the same time that we would like to kind of get more data, work on the scale, but it's important that to work on quality of the data of

**[15:57](https://www.youtube.com/watch?v=-561cZmir5Q&t=957s)** the way that we are measuring this data to be a bit more realistic of the real, uh, organism than, uh, than, than just like, you know, scale the data the way it is.

**[16:09](https://www.youtube.com/watch?v=-561cZmir5Q&t=969s)** And then my final, uh, conclusion is that for now it seems flow matching models, they're doing better, uh, for single-cell data, trying to match, uh, to the distribution, uh, and, uh, also to be able to, uh, scale these models, uh, that, you know, they can also do well on the data they haven't seen, they haven't trained on.

**[16:31](https://www.youtube.com/watch?v=-561cZmir5Q&t=991s)** We would need, you know, massive scaling, scaling of the data, I would say, and then also the quality and the way that we measure data.

**[16:39](https://www.youtube.com/watch?v=-561cZmir5Q&t=999s)** And then with that, yeah, we have like three papers, scGeneScope, PerturBench, last year in NeurIPS and then Prime Flow. Uh, check them out and, yeah, let me know if you have any questions.

**[16:48](https://www.youtube.com/watch?v=-561cZmir5Q&t=1008s)** Thank you.
