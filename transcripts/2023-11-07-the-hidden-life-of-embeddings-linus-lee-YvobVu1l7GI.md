---
title: "The Hidden Life of Embeddings: Linus Lee"
video_id: "YvobVu1l7GI"
url: "https://www.youtube.com/watch?v=YvobVu1l7GI"
upload_date: "2023-11-07"
date_precision: "exact"
duration: "18:15"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3754
---

# The Hidden Life of Embeddings: Linus Lee

[Watch on YouTube](https://www.youtube.com/watch?v=YvobVu1l7GI) · uploaded 2023-11-07 · 18:15 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/YvobVu1l7GI-hidden-life-embeddings))

## Transcript

**[00:00](https://www.youtube.com/watch?v=YvobVu1l7GI&t=0s)** [upbeat music] Everyone, I'm Linus.

**[00:15](https://www.youtube.com/watch?v=YvobVu1l7GI&t=15s)** I'm here to talk about embedding. I'm grateful to be here at the inaugural AI Engineer Conference. Who will learn something new today?

**[00:22](https://www.youtube.com/watch?v=YvobVu1l7GI&t=22s)** Yeah. Um, before I talk about that, a little bit about myself. If you don't know me already, I am Linus. I work on AI at Notion, uh, for the last year or so.

**[00:32](https://www.youtube.com/watch?v=YvobVu1l7GI&t=32s)** Before that, I did a lot of independent work prototyping, experimenting with trying out different things with language models, with traditional NLP, things like TF-IDF, BM25, to build interesting interfaces for reading and writing.

**[00:42](https://www.youtube.com/watch?v=YvobVu1l7GI&t=42s)** In particular, I worked a lot with embedding models and, uh, latent spaces of models, which is what I'll be, I'll be talking about today. But before I do that, I want to take a moment to say it's been almost a year since Notion launched Notion AI.

**[00:54](https://www.youtube.com/watch?v=YvobVu1l7GI&t=54s)** Our public beta was first announced in around November 2022. So as we get close to a year, we've, uh, been steadily launching new and interesting features inside Notion AI.

**[01:03](https://www.youtube.com/watch?v=YvobVu1l7GI&t=63s)** From November, we have AI autofill inside databases, translation, and things coming soon, though not today, so keep an eye on the space. And obviously, we're hiring, just like everybody else here.

**[01:14](https://www.youtube.com/watch?v=YvobVu1l7GI&t=74s)** We're looking for AI engineers, product engineers, machine learning engineers to tackle the full gamut of problems that people have been talking about today, agents, tool use, evaluations, data, uh, training, and all the interface stuff that, that we'll see today and tomorrow.

**[01:28](https://www.youtube.com/watch?v=YvobVu1l7GI&t=88s)** So if you're interested, please grab me and, uh, and we'll have a little chat.

**[01:33](https://www.youtube.com/watch?v=YvobVu1l7GI&t=93s)** Now, it wouldn't be a Linus talk without talking about latent spaces, so let's talk about it. Um, the, the... One of the problems that I find always motivated by is the problem of steering language models, and I always say that prompting language models feels a lot like you're steering a car from the backseat with a pool noodle.

**[01:46](https://www.youtube.com/watch?v=YvobVu1l7GI&t=106s)** Like, yes, technically, you have some control over the motion of the vehicle, so, like, there's some connection, but, like, you're not really in the driver's seat. The control isn't really there.

**[01:54](https://www.youtube.com/watch?v=YvobVu1l7GI&t=114s)** It's not really direct. There's like three layers of indirection between you and what the vehicle's doing. And that, uh, to me, trying to prompt a model, especially smaller, more efficient models that we can use for production, uh, with just tokens, just prompts, feels a lot like, uh, there's too many layers of indirection.

**[02:10](https://www.youtube.com/watch?v=YvobVu1l7GI&t=130s)** And as even the models are getting better at understanding prompts, I think there's always gonna be this fundamental barrier between indirect kind of control of models with just prompts and, and getting with the model, getting the model to do what, what we want them to do.

**[02:21](https://www.youtube.com/watch?v=YvobVu1l7GI&t=141s)** And so perhaps we can get a closer layer of control, a more direct layer of control by looking inside the model, which is where we look at latent spaces.

**[02:29](https://www.youtube.com/watch?v=YvobVu1l7GI&t=149s)** Latent spaces arise, I think, uh, most famously inside the embedding models. If you embed some piece of text, that vector of fifteen thirty-six numbers or, uh, one thousand twenty-four numbers is inside a high-dimensional vector space.

**[02:42](https://www.youtube.com/watch?v=YvobVu1l7GI&t=162s)** That's a latent space. But also you can look at vectors at the latent spaces inside activation spaces of models, inside token embeddings, inside image models, and then obviously other model architectures like autoencoders.

**[02:51](https://www.youtube.com/watch?v=YvobVu1l7GI&t=171s)** Today we're gonna be looking at embeddings at em- embedding models, but I think a lot of the general takeaways apply to other models, and I think there's a lot of fascinating research work happening inside other models as well.

**[03:01](https://www.youtube.com/watch?v=YvobVu1l7GI&t=181s)** When you look at an embedding, you kind of see this, right? You see like rows and rows of numbers. If you ever debug some kind of an embedding pipeline, you'll print out the embedding.

**[03:09](https://www.youtube.com/watch?v=YvobVu1l7GI&t=189s)** You can kinda tell it. That's like a thousand numbers, but it's just looking at like a matrix, uh, screen of numbers raining down. But in theory, there's a lot of information actually packed inside those embeddings.

**[03:18](https://www.youtube.com/watch?v=YvobVu1l7GI&t=198s)** If you get an embedding of a piece of text or image, these latent spaces, these embeddings represent, in theory, the most salient features of a text or the image that the model's using to lower its loss or do its task.

**[03:29](https://www.youtube.com/watch?v=YvobVu1l7GI&t=209s)** And so maybe if we can disentangle some meaningful attributes or features out of these embeddings, if we can look at them a little more closely and, and, and interpret them a little better, maybe we can build more expressive interfaces that let them control the model by interfering or intervening inside the model.

**[03:44](https://www.youtube.com/watch?v=YvobVu1l7GI&t=224s)** Another way to say that is that embeddings show u- embeddings show us what the model sees in a sample of input. So maybe we can read out what it sees to try to understand better what, what the model's doing.

**[03:53](https://www.youtube.com/watch?v=YvobVu1l7GI&t=233s)** And maybe we can even control the embedding intermediate activations to see, uh, what the model can generate. So let's, uh, let's see some of that.

**[04:12](https://www.youtube.com/watch?v=YvobVu1l7GI&t=252s)** So some of this some of you might have seen before, but I promise there's some new stuff at the end, so hang tight. So here's some sentence that I have.

**[04:18](https://www.youtube.com/watch?v=YvobVu1l7GI&t=258s)** It's a sentence about this novel, one of my favorite novels named Diaspora. It's a science fiction novel by Greg Egan that explores evolution and existence of post-human artificial intelligences, uh, something to do with alien civilizations and the questioning the nature of reality and consciousness, which you might be doing a lot given all the things that are happening.

**[04:35](https://www.youtube.com/watch?v=YvobVu1l7GI&t=275s)** And so I have, I have... I've trained this model that can, uh, generate some embeddings out of this text. So if I hit this Enter, it's gonna give us an embedding.

**[04:44](https://www.youtube.com/watch?v=YvobVu1l7GI&t=284s)** But it's a, it's an embedding of length two thousand and forty-eight, and so it's, it's quite large. But it's just a row of numbers, right? But then I have a, a decoder half of this model that can take this embedding and try to reconstruct the original input that may have produced this embedding.

**[04:57](https://www.youtube.com/watch?v=YvobVu1l7GI&t=297s)** So in this case, it took the original sentence. There's some variation. You can tell it's not exactly the same length maybe. But it's mostly reconstructed the original sentence, including the specific details like the title of the book and so on.

**[05:08](https://www.youtube.com/watch?v=YvobVu1l7GI&t=308s)** So we have an encoder that's going from text to embedding and a decoder that's going from embedding back to text. And now we can start to do things with the embedding to vary it a little bit and, and see what the decoder might see if we, if we make some modi- modifications to the embedding.

**[05:21](https://www.youtube.com/watch?v=YvobVu1l7GI&t=321s)** So here I've, uh, tried to kind of blur the embedding and sample some points around the embedding with this, this blur radius. And you can see the text that's generated from those blurry embeddings are...

**[05:32](https://www.youtube.com/watch?v=YvobVu1l7GI&t=332s)** They're a little off. Like, this is not the correct title. The title's kinda gone here. Um, the, the... It still kept the name Greg, but it's, it's a different person, and so there's kind of a blur, a semantic blur that's happened here.

**[05:45](https://www.youtube.com/watch?v=YvobVu1l7GI&t=345s)** But this is kind of boring. This is not really useful. What's a little more useful is trying to actually manipulate things in more meaningful directions. So now we have the same piece of text, and now here I have a bunch of controls.

**[05:55](https://www.youtube.com/watch?v=YvobVu1l7GI&t=355s)** So maybe I want to find a direction in this embedding space here. I've computed a direction where if you push an embedding in that direction, that's gonna represent a shorter piece of text of roughly the same topic.

**[06:06](https://www.youtube.com/watch?v=YvobVu1l7GI&t=366s)** And so I pick this direction, and I hit Go, and, uh, it'll try to move, push the embedding of this text in that direction and decode them out, and you can tell they're a little bit shorter.

**[06:17](https://www.youtube.com/watch?v=YvobVu1l7GI&t=377s)** Um, if I push it a little bit further even

**[06:19](https://www.youtube.com/watch?v=YvobVu1l7GI&t=379s)** So now I'm taking that shorter direction and moving a little farther along it, and, and sampling, generating text out of those embeddings again, and they're, they're even a little bit shorter.

**[06:28](https://www.youtube.com/watch?v=YvobVu1l7GI&t=388s)** But they've, they've still kept the general kind of idea, general topic.

**[06:33](https://www.youtube.com/watch?v=YvobVu1l7GI&t=393s)** And, uh, with that kind of building block, you can build really interesting interfaces. Like for example, I can, I can plop this piece of text down here, and maybe I wanna generate a couple of, a couple of sort of shorter versions.

**[06:43](https://www.youtube.com/watch?v=YvobVu1l7GI&t=403s)** Um, so this is, like, a little bit shorter. This is even, even more short. But, uh, maybe, maybe I like this version, so I'm gonna clone this over here, and I'm gonna make this, the sentiment of this sentence a little more negative.

**[06:58](https://www.youtube.com/watch?v=YvobVu1l7GI&t=418s)** And you can start to explore the latent space of, of latent space of this embedding model, this language model, by actually moving around in a kind of spatial canvas interface, which is just kind of interesting.

**[07:09](https://www.youtube.com/watch?v=YvobVu1l7GI&t=429s)** Another thing you can do with this kind of embedding model is now that we have a vague sense that there are specific directions in this space that mean specific things, we can start to more directly look at a text and ask the model, "Hey, where does this piece of text lie along your length direction or along your

**[07:24](https://www.youtube.com/watch?v=YvobVu1l7GI&t=444s)** negative sentiment direction?" So, uh, this is the original text that we've been playing with. It's pretty objective, like a Wikipedia-style piece of text. Here, I've asked ChatGPT to take the original text and, uh, make it sound a lot more pessimistic.

**[07:36](https://www.youtube.com/watch?v=YvobVu1l7GI&t=456s)** So, uh, things like the futile quest for meaning and plunging deeper into the abyss of nihilism. And, uh, and if I embed both of these, what I'm asking the model to do here is embed both of these things in the embedding space of the model, and then project those embeddings down onto each of these directions.

**[07:53](https://www.youtube.com/watch?v=YvobVu1l7GI&t=473s)** So one way to read this table is that, um, this default piece of text is at this point in this negative direction, which by itself doesn't mean anything, but it's clearly less than this.

**[08:01](https://www.youtube.com/watch?v=YvobVu1l7GI&t=481s)** So this piece of text is much further along the negative sentiment axis inside this model. When you look at other properties, like how, how much, uh, of the artistic kind of topic does it talk about, it's roughly the same.

**[08:11](https://www.youtube.com/watch?v=YvobVu1l7GI&t=491s)** The length is roughly the same. Um, the, the... Maybe the, the negative sentiment text is a bit more elaborate in its, its vocabulary. And so you can start to project these things into the meaningful directions and say, "What are the features that the model's...

**[08:25](https://www.youtube.com/watch?v=YvobVu1l7GI&t=505s)** What are the attributes that the model's, um, finding in the, in the text that we're feeding it?"

**[08:30](https://www.youtube.com/watch?v=YvobVu1l7GI&t=510s)** Uh, another way you could test out some of these ideas is by mixing embeddings. And so here I'm gonna embed both of these pieces of text. This one's the one that we've been playing with.

**[08:38](https://www.youtube.com/watch?v=YvobVu1l7GI&t=518s)** This one is a, a beginning of a short story that I wrote once. It's about this, like, town in the Mediterranean, uh, coast that's calm and, and a little bit old.

**[08:47](https://www.youtube.com/watch?v=YvobVu1l7GI&t=527s)** And, um, both of these have been embedded, and so I'm gonna say just this is a 2,000-dimensional embedding. I'm gonna say, "Give me a new embedding that's just the first thousand or so dimensions from the one embedding, and then take the last thousand dimensions of the second embedding and just, like, slam them together and have this new

**[09:02](https://www.youtube.com/watch?v=YvobVu1l7GI&t=542s)** embedding." And naively, you wouldn't really think that that would amount to much, so it would be kind of gibberish. But actually, if you generate some samples from it, um, you can tell, you can see in a bit, uh, you get a sentence that's kind of a semantic mix of both.

**[09:16](https://www.youtube.com/watch?v=YvobVu1l7GI&t=556s)** You have structural similarities to, to both of those things, like you have this structure where there's a quoted kind of title of a book in the beginning. There's topical similarities.

**[09:23](https://www.youtube.com/watch?v=YvobVu1l7GI&t=563s)** There's structu- There's, uh, punctuation similarities, tone similarities. And so this is an example of interpolating in latent space.

**[09:31](https://www.youtube.com/watch?v=YvobVu1l7GI&t=571s)** The last thing I have, I have, uh, you may have seen on Twitter is, um, about, okay, I have this, an embedding model, and I have kind of an un-embedding model that works pretty well.

**[09:41](https://www.youtube.com/watch?v=YvobVu1l7GI&t=581s)** Can I use this un-embedding model and somehow fine-tune it or otherwise adapt it so it can read out text from other kinds of embedding spaces? So this is the same sentence we've been using.

**[09:50](https://www.youtube.com/watch?v=YvobVu1l7GI&t=590s)** But now when I hit this Run button, it's gonna embed this text, not using my embedding model, but using OpenAI's ada, text-ada-002. Uh, and then there's a linear adapter that I've trained so that my decoder model can read out not from my embedding model but from OpenAI's embedding space.

**[10:07](https://www.youtube.com/watch?v=YvobVu1l7GI&t=607s)** So I'm gonna embed it. It's gonna try to decode out the text from given just the OpenAI embedding. And, uh,

**[10:16](https://www.youtube.com/watch?v=YvobVu1l7GI&t=616s)** you can see, okay, it's not, it's not as perfect. But there's a surprising amount of detail that we've recovered out of just the embedding with no reference to the source text.

**[10:24](https://www.youtube.com/watch?v=YvobVu1l7GI&t=624s)** So you can see this proper noun Diaspora. It's, like, surprisingly still in there. Um, this feature where there's a, a quoted title of a book is in there. It's roughly about the same topic, things like the rogue AI.

**[10:35](https://www.youtube.com/watch?v=YvobVu1l7GI&t=635s)** Um, sometimes when I, when I rerun this, there's also references to the author where the name is roughly correct. So even surprising, uh, thing, features like proper nouns, punctuation, things like the quotes, uh, general structure and topic obviously, those are recoverable given just the embedding because the, the kind of deta- amount of detail that these high, high-capacity

**[10:53](https://www.youtube.com/watch?v=YvobVu1l7GI&t=653s)** embedding spaces have. But not only can you do this in the text space, you can also do this in image space. So, um, here I have a, I have a few prepared files.

**[11:03](https://www.youtube.com/watch?v=YvobVu1l7GI&t=663s)** Um, let's start with me. And, um, for dumb technical reasons, I have to put two of me in. And then let's try to interpolate in this image space. So this is now using CLIP, CLIP's embedding space.

**[11:15](https://www.youtube.com/watch?v=YvobVu1l7GI&t=675s)** I'm gonna try to generate, say, like six images in between, uh, me and the, the Notion avatar version of me, the cartoon version of me, if the back end will warm up.

**[11:26](https://www.youtube.com/watch?v=YvobVu1l7GI&t=686s)** Cold-starting models is sometimes difficult. Uh, there we go. So now it's generating six images, bridging kind of, interpolating between the photographic version of me and the cartoon version of me.

**[11:39](https://www.youtube.com/watch?v=YvobVu1l7GI&t=699s)** Uh, and, uh, again, it's not perfect. But you can see here, it's on the left, it's, it's quite photographic. And then as you move further down this interpolation, you're, you're seeing, uh, more kind of cartoony features appear.

**[11:51](https://www.youtube.com/watch?v=YvobVu1l7GI&t=711s)** And, uh, it's actually quite a surprisingly smooth transition. Um, another thing you can do on top of this is you can, you can do text manipula- nations as well because CLIP is a multimodal text and image model.

**[12:01](https://www.youtube.com/watch?v=YvobVu1l7GI&t=721s)** And so I can say, this time let's add some text. I'm gonna subtract the vector for a photo of a smiling man, and instead I'm gonna add the vector for a photo of a very sad, crying man.

**[12:18](https://www.youtube.com/watch?v=YvobVu1l7GI&t=738s)** Uh, and then I'll, I'll embed these pieces of text. And I, empirically, I find that for text, I have to be a little more careful, so I'm gonna dial down how much of those vectors I'm adding and subtracting, and then generate six again.

**[12:31](https://www.youtube.com/watch?v=YvobVu1l7GI&t=751s)** And [audience laughs] it's taking a bit. Okay. [audience laughs] I'm really sad. [audience laughs]

**[12:48](https://www.youtube.com/watch?v=YvobVu1l7GI&t=768s)** And you can do, you can do even more fun things, like you can try to add, like, here's a photo of a beach. I'm gonna try to add some, some beach in this.

**[12:55](https://www.youtube.com/watch?v=YvobVu1l7GI&t=775s)** This time maybe just generate four, for sake of time. Um,

**[13:01](https://www.youtube.com/watch?v=YvobVu1l7GI&t=781s)** or maybe there's a bug and it won't let me generate.

**[13:13](https://www.youtube.com/watch?v=YvobVu1l7GI&t=793s)** So in all these demos that I've done, both in the text and image domain... Okay, the beach didn't quite survive the, uh, the latent space arithmetic. But, uh, in all these, all these, uh, demos, the only thing I'm doing is calculating vectors, calculating embeddings for examples, and, uh, and embedding them and just adding them together and some

**[13:29](https://www.youtube.com/watch?v=YvobVu1l7GI&t=809s)** norm- with some normalization. And it's surprising that just by doing that, you can try to manipulate, um, interesting features in, in text and images. And with this, you can also do things like, uh, add style and subject at the same time.

**[13:40](https://www.youtube.com/watch?v=YvobVu1l7GI&t=820s)** You can, uh... This is a cool image that I thought I, I generated when I made my first demo, and then you can also do some pretty smooth transitions between landscape imagery.

**[13:49](https://www.youtube.com/watch?v=YvobVu1l7GI&t=829s)** So that's interesting. Um, in all these prototypes, one principle that I've tried to reiterate to myself is that oftentimes when you're studying these very complex, sophisticated, um, models, you don't really necessarily have the ability to look inside and say, "Okay, what's, what's happening?"

**[14:07](https://www.youtube.com/watch?v=YvobVu1l7GI&t=847s)** Not even get an intuitive understand- even getting an intuitive understanding of what is the model thinking, what is the model looking at can be difficult. And I think these are some of the ways that I've tried to render the in- these invisible parts of the model a little bit more visible to let you more, a little bit

**[14:19](https://www.youtube.com/watch?v=YvobVu1l7GI&t=859s)** more directly observe exactly what the model is, um, the, the what representations the model is operating in. And sometimes you can also take those and directly interact or let humans directly interact with the representations to explore what these spaces represent.

**[14:34](https://www.youtube.com/watch?v=YvobVu1l7GI&t=874s)** Um, and I think there's a, there's a ton of interesting, pretty groundbreaking research that's happening here. Um, on the left here is the Othello World Model paper, which is fascinating.

**[14:42](https://www.youtube.com/watch?v=YvobVu1l7GI&t=882s)** Neurons in a Haystack. And then on the right is a very, very recent... I had to add this in last minute because it's super relevant. Um, in a lot of these examples, I've calculated these feature dimensions by just giving examples and calculating centroids between them.

**[14:54](https://www.youtube.com/watch?v=YvobVu1l7GI&t=894s)** But here, Anthropic's new work, along with other work from Conjecture and other labs, have found unsupervised ways to try to automatically discover these dimensions inside models, so that's super exciting.

**[15:03](https://www.youtube.com/watch?v=YvobVu1l7GI&t=903s)** And in general, I'm really excited to see latent spaces that appear to encode, you know, by some definition, interpretable, controllable representations of the model's input and output. Um, I wanna talk a little bit in the last few minutes about the models that I'm using.

**[15:16](https://www.youtube.com/watch?v=YvobVu1l7GI&t=916s)** The text model is a custom model. Um, I won't talk, I won't go into too much detail, but it's fine-tuned from a T5 checkpoint with- as a denoising autoencoder.

**[15:24](https://www.youtube.com/watch?v=YvobVu1l7GI&t=924s)** It's an encoder-decoder transformer with some modifications that you can see in the code. Um, so here's a general transformer, encoder on the left, decoder on the right. I have some pooling layers to get an embedding.

**[15:33](https://www.youtube.com/watch?v=YvobVu1l7GI&t=933s)** This is like a normal T5 em- embedding model stack. And then on the right, I have this special kind of gated layer that pulls from the embedding to, uh, to decode from the embedding.

**[15:43](https://www.youtube.com/watch?v=YvobVu1l7GI&t=943s)** You can look at the code. It's a little more eas- uh, easy to understand. But we take this model, and we can adapt it to other models as well, as we saw with the OpenAI e- embedding recovery.

**[15:52](https://www.youtube.com/watch?v=YvobVu1l7GI&t=952s)** And so on the left is the normal training regime, where you have an encoder, you get an embedding, and you try to reconstruct the text. On the right, we just train this linear adapter layer to go from embedding of a different model to then reconstruct the text with a normal decoder.

**[16:06](https://www.youtube.com/watch?v=YvobVu1l7GI&t=966s)** Um, and today I'm excited to share that these models that I've been demoing with, uh, that you may have asked about before, are open on Hugging Face. So you can go download them and try them out now.

**[16:15](https://www.youtube.com/watch?v=YvobVu1l7GI&t=975s)** Uh, these are the links. On the left is the Hugging Face models, and then there's a Colab notebook that lets you get started really quickly and try to do things like interpolation and interpretation of these features.

**[16:24](https://www.youtube.com/watch?v=YvobVu1l7GI&t=984s)** Uh, and so if you find any interesting results with these, please let me know. And, and if you have any questions, also reach out and I'll be able to help you out.

**[16:31](https://www.youtube.com/watch?v=YvobVu1l7GI&t=991s)** The image model that I was using at the end was Kakao Brain's Karlo. Excited to see Korea, um, stepping up there. In this model, this model is an unCLIP model, which is trained kind of like the way that DALL-E 2 was trained, as a diffusion model that's trained to invert CLIP embeddings, so go from CLIP embeddings of images

**[16:46](https://www.youtube.com/watch?v=YvobVu1l7GI&t=1006s)** back to text. And that lets us do similar things as the text model that, that we used.

**[16:52](https://www.youtube.com/watch?v=YvobVu1l7GI&t=1012s)** In all this prototyping, I think a, a general principle, and if you have, if you have one takeaway from this talk, it's that when you're working with these really complex models and, uh, kind of inscrutable pieces of data, if you can get something into a thing that feels like it can fit in your hand, that you can

**[17:05](https://www.youtube.com/watch?v=YvobVu1l7GI&t=1025s)** play with, that you can concretely see and observe and interact with, can be directly manipulated, visualized, all these things, all the tools and prototypes that you can build around these things I think help us get a deeper understanding of how these models work and how we can improve them.

**[17:18](https://www.youtube.com/watch?v=YvobVu1l7GI&t=1038s)** Um, and in that way, I think models, language models and image models, generation- generative models are a really interesting laboratory for knowledge, for studying how these, how these, um, different kinds of modalities can be represented.

**[17:32](https://www.youtube.com/watch?v=YvobVu1l7GI&t=1052s)** And, um, Bret Victor said, "The purpose of a thinking medium is to bring thought outside the head, to represent these concepts in a form that can be seen with the senses and manipulated with the body.

**[17:41](https://www.youtube.com/watch?v=YvobVu1l7GI&t=1061s)** In this way, the medium is literally an extension of the mind." And I think that's a great poetic way to kind of describe the, the philosophy that I've approached a lot of my prototyping with.

**[17:51](https://www.youtube.com/watch?v=YvobVu1l7GI&t=1071s)** So if you follow some of these principles and try to dig deeper in what the models are actually looking at, build interfaces around them, I think more humane interfaces to knowledge are possible.

**[18:00](https://www.youtube.com/watch?v=YvobVu1l7GI&t=1080s)** I'm really excited to see that future. Thank you. [audience applauds] [outro music]
