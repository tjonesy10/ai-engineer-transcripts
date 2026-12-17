---
title: "How Google DeepMind is researching the next Frontier of AI for Gemini — Raia Hadsell, VP of Research"
video_id: "zZsTVBXcbow"
url: "https://www.youtube.com/watch?v=zZsTVBXcbow"
upload_date: "2026-04-18"
date_precision: "exact"
duration: "20:37"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3115
---

# How Google DeepMind is researching the next Frontier of AI for Gemini — Raia Hadsell, VP of Research

[Watch on YouTube](https://www.youtube.com/watch?v=zZsTVBXcbow) · uploaded 2026-04-18 · 20:37 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/zZsTVBXcbow-google-deepmind-is-researching-next-frontier-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=0s)** [upbeat music] Our next speaker is VP of Research at Google DeepMind.

**[00:19](https://www.youtube.com/watch?v=zZsTVBXcbow&t=19s)** Please join me in welcoming to the stage Raia Hadsell. [upbeat music] [clapping]

**[00:34](https://www.youtube.com/watch?v=zZsTVBXcbow&t=34s)** Hello, everyone. Wonderful. Uh, what a lovely full room and good smiles. I heard the, uh, dig on Google there at the end. [laughing] I, I d- I did catch that.

**[00:44](https://www.youtube.com/watch?v=zZsTVBXcbow&t=44s)** Um, so my name is Raia Hadsell. Uh, I've been a part of, uh, DeepMind, uh, for the last, uh, almost 13 years, and I'm very happy to have AI Engineer come here to London.

**[00:58](https://www.youtube.com/watch?v=zZsTVBXcbow&t=58s)** I'm also, uh, very proud this year to be, uh, a UK AI ambassador, so I help the government, um, academia, industry sort of bridge those, those gaps. Um, and, uh, yes, I'm [REDACTED:origin] by birth, but I've been here for long enough, um, that I can count myself among the proud [REDACTED:origin] as well.

**[01:20](https://www.youtube.com/watch?v=zZsTVBXcbow&t=80s)** So I'm going to talk a little bit about frontier AI and the future of intelligence.

**[01:26](https://www.youtube.com/watch?v=zZsTVBXcbow&t=86s)** Uh, to start, a little bit of a, of a longer, um, introduction to who I am. Uh, it's good to be as old as I am. You get to look at this by the decades.

**[01:35](https://www.youtube.com/watch?v=zZsTVBXcbow&t=95s)** So in the '90s, I did my undergraduate degree in philosophy of religion. Um, was definitely not a, not a computer scientist yet. Um, uh, but I really enjoyed it, before you ask.

**[01:50](https://www.youtube.com/watch?v=zZsTVBXcbow&t=110s)** Uh, uh, yes, I learned a lot, and I'm glad that I did it. And no, it hasn't been very useful since. [laughing]

**[01:57](https://www.youtube.com/watch?v=zZsTVBXcbow&t=117s)** Um, in the 2000s, I did a bit of a pivot, uh, moved into computer science, uh, after some, some good advice from those close to me, and spent my PhD years in New York City working on, uh, convolutional networks, neural networks for robots, uh, with, uh, with Yann LeCun.

**[02:17](https://www.youtube.com/watch?v=zZsTVBXcbow&t=137s)** Uh, just a lot of fun. Um, I then in the 2010s made the decision to join a small group of, uh, curious, um, scrappy, uh, individuals working at DeepMind.

**[02:32](https://www.youtube.com/watch?v=zZsTVBXcbow&t=152s)** Um, it was a group of about, um, uh, 30, 40 people at the time. And, uh, we spent the rest of that decade working on things like Atari video games, uh, Go, StarCraft, and some robotics.

**[02:46](https://www.youtube.com/watch?v=zZsTVBXcbow&t=166s)** Um, a lot of fun. And, um, uh, now I am a VP, uh, within DeepMind. I help run about a group of about 1,200 scientists and engineers, um, across 10 labs.

**[03:03](https://www.youtube.com/watch?v=zZsTVBXcbow&t=183s)** Um, um, and, uh, we're working on a lot of different things. I'll tell you about three of those.

**[03:11](https://www.youtube.com/watch?v=zZsTVBXcbow&t=191s)** Um, so first, uh, frontier AI is, uh, an area where, um, we really are trying to make sure that we are staying in the front. So we're thinking about what are the next architectures that we're going to use for Gemini?

**[03:27](https://www.youtube.com/watch?v=zZsTVBXcbow&t=207s)** What are the next problems that only AI, uh, can really address? Um, and how are we going to build the future of intelligence? And that's thinking not just about artificial intelligence, but it's create the future of human intelligence as well, and even robotics intelligence as well.

**[03:47](https://www.youtube.com/watch?v=zZsTVBXcbow&t=227s)** Um, we are all on this, uh, journey together, and I think that it's important to think about how, how humans change as well as the technology. Um, our approach, we look for root nodes.

**[03:59](https://www.youtube.com/watch?v=zZsTVBXcbow&t=239s)** You know, we're not gonna waste time on the leaves. We're gonna really find for a big problem space that hasn't been solved, what are-- how deep can we go?

**[04:08](https://www.youtube.com/watch?v=zZsTVBXcbow&t=248s)** Find the deepest problems and solve those in order to then enable, um, a lot of downstream stream impact. Um, we partner, you know, really with the world. I really think about it very broadly and think about who are the partners that can help us find those root nodes and solve those problems, and also atta- you know, bring

**[04:29](https://www.youtube.com/watch?v=zZsTVBXcbow&t=269s)** it to the, to the leaf nodes, and solving problems that are worth solving. Um, the motto or the mission of DeepMind, um, is to build AI responsibly, uh, for the benefit of humanity, so I really take that seriously.

**[04:43](https://www.youtube.com/watch?v=zZsTVBXcbow&t=283s)** We want to build pro- build-- uh, solve problems that are worth solving. Um, all right. So, uh, we work in a lot of different areas within frontier AI, um, in DeepMind.

**[04:54](https://www.youtube.com/watch?v=zZsTVBXcbow&t=294s)** These are sort of some of the different, uh, categories. I'm not gonna tell you about all of them, so you can, uh, just, uh, maybe keep those a mystery.

**[05:04](https://www.youtube.com/watch?v=zZsTVBXcbow&t=304s)** Um, but I'll just pick out a couple. So first, in advanced models, um, I actually wanted to, uh, bring up, uh, an embedding model. So the theme of this talk overall is things that are not directly language models.

**[05:18](https://www.youtube.com/watch?v=zZsTVBXcbow&t=318s)** Um, and in the modeling space, I wanted to talk about embedding models. To start that out, I'll ask if anyone knows what a Jennifer Aniston cell is.

**[05:31](https://www.youtube.com/watch?v=zZsTVBXcbow&t=331s)** Aha, I got a few neuroscience-- neuroscientists in the room. So this is actually a concept from neuroscience, um, where we've discovered that, uh, there are not just a single cell, but a small number of neurons that will encode for a specific thing, as in a specific person, and that those combinations of neurons that only activate for that

**[05:55](https://www.youtube.com/watch?v=zZsTVBXcbow&t=355s)** one person or that one thing or that one place. Those cells are actually very robust. They, uh, activate regardless of modality. Um, and this is used by the brain very, very, very fast retrieval for recognition, um, and for comparison functions.

**[06:14](https://www.youtube.com/watch?v=zZsTVBXcbow&t=374s)** Uh, so that means that when I say the name Jennifer Aniston, or if I showed you a picture or a video, or if you even heard her voice, if you knew her, if you were enough of a fan, then those-- all those different modalities lead to the same set of cells activating.

**[06:30](https://www.youtube.com/watch?v=zZsTVBXcbow&t=390s)** Um, so we want that in a, uh, artificial neural network, um, for the same reason. We want fast retrieval, recognition, and comparison. Um, and so we can train what's called an embedding model, uh, in order to encode for those concepts, in order to be more robust, um, to different, uh, different ways the information can be presented, um,

**[06:55](https://www.youtube.com/watch?v=zZsTVBXcbow&t=415s)** and to be very, very good at sort of understanding what is the comparison between these different activations. Use contrastive losses. One of the reasons why I like this space is that because I did my PhD work in part looking at Siamese neural networks, which was an early way of understanding what is a contrastive loss function.

**[07:17](https://www.youtube.com/watch?v=zZsTVBXcbow&t=437s)** Um, and so these, these embedding, uh, uh, functions are really critical companion to generative AI. Sometimes we want to generate, sometimes we want to retrieve.

**[07:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=453s)** Um, so the group at Google has been working on this for a long time, and just recently we've actually released Gemini Embedding 2. So this is exciting to me because it really is sort of the, the ideal.

**[07:44](https://www.youtube.com/watch?v=zZsTVBXcbow&t=464s)** It is fully omnimodal. Um, it uses, uh, uh, it's derived from Gemini. Um, so it's got sort of that level of, of knowledge and understanding of the world. And it is-- and it allows extremely, extremely good retrieval.

**[08:02](https://www.youtube.com/watch?v=zZsTVBXcbow&t=482s)** Um, uh, in a little bit more, more detail then, um, why is it good that it is unified and multimodal? It means that you don't have to have different steps to try to bring things together and ma-map them together.

**[08:17](https://www.youtube.com/watch?v=zZsTVBXcbow&t=497s)** You can be truly end to end and not lose information by trying to combine audio information, visual information, text information together. Um, so you can get a single vector that represents text, uh, uh, up to eight thousand, eight K tokens, um, uh, a hundred and twenty-eight seconds of video, eighty seconds of

**[08:41](https://www.youtube.com/watch?v=zZsTVBXcbow&t=521s)** audio, um, and a full PDF. And together that can give you a lot of information. You can then use that, um, to be able, uh, to use it for retrieval, um, uh, for, for, for querying, um, for agentic logic and other things.

**[09:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=540s)** Um, we also use something called the matri- Matryoshka Representation Learning, MRL, um, and that allows us to have dif-- be able to have the same network but represent different, uh, dimensions.

**[09:13](https://www.youtube.com/watch?v=zZsTVBXcbow&t=553s)** So for instance, you could start out doing a retrieval, uh, using only, uh, two hundred and fifty-six dimensions for your embedding, and then you can expand that to get to more expressiveness.

**[09:26](https://www.youtube.com/watch?v=zZsTVBXcbow&t=566s)** Um, so, uh, this also-- this gives us-- we can demonstrate that we have-- this allows us to have a unified, um, semantic space, um, and really state-of-the-art quality. Uh, so, um, uh, just something that's come out recently that I think should-- it doesn't get talked about quite as often as language models, but it's really important as that,

**[09:48](https://www.youtube.com/watch?v=zZsTVBXcbow&t=588s)** uh, companion, I think. All right. Next, I wanted to quickly talk about another thing that is not a language model. This is not a language model at all. There's no language involved.

**[10:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=600s)** Um, and this is work that we've done on the weather. Uh, in London, it rains a lot. Um, and a few years ago, there was a, um, uh, a informatics, uh, scientist at the Met Office, Meteorological Office for the UK, the UK's weather agency, that said, "Can you predict better rainfall than our physics-based models, um, using AI?"

**[10:24](https://www.youtube.com/watch?v=zZsTVBXcbow&t=624s)** And I said, "I don't know. Interesting problem. Let me take this back to the team." Took this back to the team, um, at DeepMind. We started working on this, and we discovered, yes, you know what?

**[10:35](https://www.youtube.com/watch?v=zZsTVBXcbow&t=635s)** Predicting the weather, even though it is a very, very hard problem using a physics simulation of the atmosphere, is actually quite tractable for neural network models, given that we have forty years of data, forty years of global data on what the weather is.

**[10:56](https://www.youtube.com/watch?v=zZsTVBXcbow&t=656s)** Um, so a couple of years ago, we came out with GraphCast. Um, GraphCast, uh, predicts the, uh, predicts the state of the atmosphere up to fifteen days out, um, everywhere on Earth and for many different variables.

**[11:12](https://www.youtube.com/watch?v=zZsTVBXcbow&t=672s)** And this uses a spherical graph neural network. Uh, can think about this, uh, uh, en-encompassing the Earth and having nodes that go all the way from the surface of the Earth all the way up into the lower stratosphere.

**[11:27](https://www.youtube.com/watch?v=zZsTVBXcbow&t=687s)** Um, and we actually feed in and then predict in an autoregressively a hundred different atmospheric, uh, variables, for instance, uh, wind speed, temperature, and humidity, as shown here. Um, and this worked very well.

**[11:42](https://www.youtube.com/watch?v=zZsTVBXcbow&t=702s)** Here's a, a quick example. We were excited to see this, um, in late twenty twenty-four. This is Hurricane Lee, sort of comes into the Atlantic, pauses for a moment, and then takes a, takes a, a turn to the north, speeds up, and makes landfall on Nova Scotia.

**[12:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=720s)** Um, the total-- this total video is a- uh, nine days' worth, so that's how far the, the hurricane moves. And this is actually the output of the graph neural network.

**[12:11](https://www.youtube.com/watch?v=zZsTVBXcbow&t=731s)** That's its prediction. And the prediction that it made is accurate nine days out of where that landfall is going to be.

**[12:20](https://www.youtube.com/watch?v=zZsTVBXcbow&t=740s)** In comparison, the best gold standard models, um, uh, that are, that are physics-based were only accurate six days out as to where that landfall was going to be. When you're talking about a major hurricane hitting land, three days is really important.

**[12:39](https://www.youtube.com/watch?v=zZsTVBXcbow&t=759s)** Um, so with this we said, "Okay, this is important, and we're going to keep on pushing the science." So the team developed the next model. We called this GenCast, and the difference here is that this model, while also based on a mesh, um, is probabilistic, and it has a higher accuracy and a higher efficiency.

**[12:58](https://www.youtube.com/watch?v=zZsTVBXcbow&t=778s)** The weather is fundamentally chaotic, and we wanna know what's happening, um, on the tails, and so having a model that's probabilistic i- allows us to do that, allows this to be operationalized and used for actual weather prediction.

**[13:12](https://www.youtube.com/watch?v=zZsTVBXcbow&t=792s)** Um, GenCast also was more accurate, so when we compared it to 1,300 gold standard, uh, benchmarked weather forecasts, then this was more accurate 97% of the time, and it was also, uh, could be-- we could produce that 15-day forecast in eight minutes on a single chip instead of hours on a very large supercomputer.

**[13:37](https://www.youtube.com/watch?v=zZsTVBXcbow&t=817s)** So much different sort of space of the solution that we are proposing. Um, and just this last year, this team is relentless. They're constantly coming up with new models, um, and so the latest one is called FGN, uh, Functional Generative Network.

**[13:53](https://www.youtube.com/watch?v=zZsTVBXcbow&t=833s)** This directly predicts cyclones. Rather than predicting the weather and then having to add on a cyclone detector as sort of post-processing, this actually incorporates the, the categorization, the recognition of cyclones, their trajectory, their wind speed, and the formation of the eye directly into the network.

**[14:13](https://www.youtube.com/watch?v=zZsTVBXcbow&t=853s)** We train for that, which means that it's much better. Um, so this has already been used, um, in the US by the National Hurricane Center, um, and they are very, very excited by how much, um, of an advantage this now gives.

**[14:26](https://www.youtube.com/watch?v=zZsTVBXcbow&t=866s)** Um, so, uh, this, this will, uh, hopefully be used worldwide in, in the coming years.

**[14:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=873s)** All right. Lastly, I wanted to use the last few minutes to talk about, again, something that is not s- uh, language model based, so this is world models. Um, and this actually came out of work that DeepMind has done on games and simulation for a long time.

**[14:51](https://www.youtube.com/watch?v=zZsTVBXcbow&t=891s)** Um, we've been working on Atari, on Go, on StarCraft, um, and then on, you know, MuJoCo-type environments for robotics, because we wanted to understand, um, agency and the environment.

**[15:05](https://www.youtube.com/watch?v=zZsTVBXcbow&t=905s)** We started focusing more and more on not just the training the agent, but creating the in-- an, an infinite environment.

**[15:14](https://www.youtube.com/watch?v=zZsTVBXcbow&t=914s)** You know, when we-- when I did work on, uh, locomotion here, um, then... Oh, that's not playing well.

**[15:25](https://www.youtube.com/watch?v=zZsTVBXcbow&t=925s)** Maybe this will play. I'm gonna jump forward to Genie 1. So we wanted, uh, so this is Genie 1. It could only run for a few seconds, but you could say, "Hey, I want this type of a world," and then you could produce this little platformer 2D game environment where you could jump around for a few seconds,

**[15:43](https://www.youtube.com/watch?v=zZsTVBXcbow&t=943s)** and it would actually respond to whether you hit the, the left or the right, and it could produce a reasonable diversity of different-looking platformer type of worlds. This was enough to say, "Hmm, we might have something here.

**[15:56](https://www.youtube.com/watch?v=zZsTVBXcbow&t=956s)** Let's scale up. Let's scale up the data, um, and train again. Improve the method

**[16:03](https://www.youtube.com/watch?v=zZsTVBXcbow&t=963s)** and train again, now on 3D games." Then we produced Genie 2. Genie 2 is, uh, is interactive, but it's not yet real time, so you need to go awfully slowly.

**[16:16](https://www.youtube.com/watch?v=zZsTVBXcbow&t=976s)** Um, um, and it can, uh, produce 3D environments, but it couldn't do anything that was really real-world type of quality, uh, and, uh, uh, hi- more higher definition.

**[16:29](https://www.youtube.com/watch?v=zZsTVBXcbow&t=989s)** Um, so we were working on that, and then along came Veo 3. [audience cheering] All right.

**[16:38](https://www.youtube.com/watch?v=zZsTVBXcbow&t=998s)** Now [laughs] All right. Well, now I am out of time, but I will still take another, another minute or two to just show, show you these. Um, so this is saying that-- telling Genie, "I want a world where I'm walking down a muddy lane in Kent."

**[16:58](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1018s)** Um, uh, this looks not far from my house. The fun thing here is that you look down at yourself, and you realize that you actually have a body. You're actually interacting with the world.

**[17:07](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1027s)** It's a little bit odd to, uh, to know what's coming out of this model. It's really understood not just the appearance of a lane in Kent, but actually what it takes to engage with that, make the water move, and to walk forward.

**[17:22](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1042s)** Um, of course, it's not just scenes that are walking. We can very happily, uh, ski, um, uh, and so you can create an environment where you can engage with the world in so many different, different ways.

**[17:39](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1059s)** Um, here's an example where it says Original there. That's-- we started this, we prompted this with a fragment of video, and now it's changed to Genie, Genie 3. So this is an artist.

**[17:52](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1072s)** He made those-- that-- those first few seconds, and then we used that to prompt Genie and bring this world to life. He was so tickled to see that we could take a little snippet of his world that he had laboriously created and bring that to life in a way that means that you can fly through it.

**[18:07](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1087s)** You can bounce off of this thing, and it remembers that, oh, here's that, here's that weird structure there, and go back to that and fly through there. Um, so these environments are not only diverse and interactive.

**[18:21](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1101s)** High quality. They also have, uh, memory. So the prompt here was, "I'm an origami lizard in an origami world," [laughs] and this is what you get. And we use this as a nice little test that I can spend, you know, uh, I can spend a minute running in one direction, run back, uh, to the start, and everything is

**[18:40](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1120s)** exactly as it was at the beginning, um, because we have a really good memory. Working in these environments gives us consistency and control.

**[18:50](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1130s)** Um, and lastly, we have, uh, we're able to prompt this world as you're in it. So that means that, um, while I'm in a world that might be a little bit boring.

**[18:59](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1139s)** Here I am, you know, this is a world saying I'm walking down the [REDACTED:location] in London here,

**[19:07](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1147s)** uh, near the DeepMind office. Well, what happens if I prompt it at the same time? Then what happens? [laughing]

**[19:15](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1155s)** Ah. I've just changed the world that I'm in.

**[19:19](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1159s)** Can change it again. There we go. Immediately the world is, is, i- is different. And one more time just for fun. [laughing]

**[19:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1173s)** I love the idea of a new form of gaming where I could be adversarially prompting your experience of a world. It just creates a whole different sort of, um, entertainment, a whole world, a whole new frontier, um, that I think can be really amazing.

**[19:52](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1192s)** Not just for entertainment, but for education as well. Um, the ability to be able to go into a world in order to learn about it, I think is incredibly powerful, um, and may well be something that, that, that we see more and more of.

**[20:06](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1206s)** Um, and, uh, with that, I will, uh, say thank you. And just a quick call-out that tomorrow morning, um, my, uh, colleague Omar is going to talk about Gemma 4, which is a language model. [laughs]

**[20:19](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1219s)** All right. Thank you. [applauding] [upbeat electronic music]
