---
title: "The Coherence Trap: Why LLMs Feel Smart (But Aren’t Thinking) - Travis Frisinger"
video_id: "u825uxb7LnA"
url: "https://www.youtube.com/watch?v=u825uxb7LnA"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "20:47"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3622
---

# The Coherence Trap: Why LLMs Feel Smart (But Aren’t Thinking) - Travis Frisinger

[Watch on YouTube](https://www.youtube.com/watch?v=u825uxb7LnA) · uploaded 2025-06-03 · 20:47 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/u825uxb7LnA-coherence-trap-why-llms-feel-smart-but))

## Transcript

**[00:00](https://www.youtube.com/watch?v=u825uxb7LnA&t=0s)** Hi, my name is Travis Frisinger. I'm the technical director of AI at 8th Light, and I'm here to talk to you about The Coherence Trap, or why prompting feels like magic, but isn't.

**[00:12](https://www.youtube.com/watch?v=u825uxb7LnA&t=12s)** This is a top-down talk focused on how I understand LLMs. It's about explaining why LLMs work so well when we know they're not intelligent and they lack intent or desire.

**[00:24](https://www.youtube.com/watch?v=u825uxb7LnA&t=24s)** It's very much a story about chasing a feeling across experiments, analysis, and finally formulating a theory.

**[00:32](https://www.youtube.com/watch?v=u825uxb7LnA&t=32s)** Let's step back to November twenty twenty-two. Uh, GPT-3.5 was released. A lot of hype in the news about it, uh, and I promptly went to go check it out.

**[00:43](https://www.youtube.com/watch?v=u825uxb7LnA&t=43s)** I'm sure like a lot of us did.

**[00:46](https://www.youtube.com/watch?v=u825uxb7LnA&t=46s)** I was very quickly disappointed. While it had shown some advancements in certain areas, like it could help me improve an email and do other things that I wasn't used to doing with a chatbot, my experience with chatbots had been kind of very customer support type of focused activities.

**[01:02](https://www.youtube.com/watch?v=u825uxb7LnA&t=62s)** Uh, it was very brittle in its understanding. Uh, its surface-level fluency often collapsed at edge cases. It had prompt sensitivity, so small wording changes, obviously context limits, and overall felt very hyped up, right?

**[01:17](https://www.youtube.com/watch?v=u825uxb7LnA&t=77s)** Overhyped. Uh, and then GPT-4 came out not much later. I think it was about January of twenty twenty-three. Uh, and you know, it was a very uncanny moment. My brain started to tingle as the words seemed to align eff-effortlessly on the screen.

**[01:34](https://www.youtube.com/watch?v=u825uxb7LnA&t=94s)** So what happened here? You know, I wasn't alone. Other folks like Microsoft, uh, Research published a paper, Sparks of Artificial General Intelligence: Early Experiments with GPT-4. Ethan Mollick, uh, a pretty well-known academic in this space, uh, started conducting some more research, I think doing a little writing as well around this.

**[01:53](https://www.youtube.com/watch?v=u825uxb7LnA&t=113s)** Uh, and overall, you know, there was, there was something we were all noticing, right? Like it surpassed anything we'd known before. Uh, just that experience, that interaction, that perceived level of utility was something that we hadn't, uh, encountered, or at least I hadn't encountered in my experiences with AI.

**[02:12](https://www.youtube.com/watch?v=u825uxb7LnA&t=132s)** Something had fundamentally shifted. Uh, specifically, you know, when output felt like understanding. It's the moment when AI transcends mere text generation and displays something eerily similar to comprehension, hence the Microsoft paper on AGI.

**[02:29](https://www.youtube.com/watch?v=u825uxb7LnA&t=149s)** I didn't feel that that was adequately capturing what I was feeling. I felt there was a space in between these really, like, very dumb chatbots to AGI, um, and I wanted to explore that a little bit more.

**[02:42](https://www.youtube.com/watch?v=u825uxb7LnA&t=162s)** So what did I do? Well, [chuckles] I do what I do. I started doing experiments. I'm a bit of an engineer and a scientist, um, you know, just as comfortable writing some research papers as I am, like, producing production code.

**[02:55](https://www.youtube.com/watch?v=u825uxb7LnA&t=175s)** Uh, so I started digging to understand. Where did I start? Not where I would have expected. I started with a live stream, uh, mainly 'cause it was a low-friction way.

**[03:06](https://www.youtube.com/watch?v=u825uxb7LnA&t=186s)** My colleague I was talking to about the idea had recommended it. She's known others that, you know, had gotten traction with this, not specifically around AI, but just thought leadership.

**[03:17](https://www.youtube.com/watch?v=u825uxb7LnA&t=197s)** So I fired up the YouTube stream and started working with ChatGPT in a live scenario. Uh, I did pair programming. Uh, I called it chat-assisted programming. Others called it chat-oriented programming.

**[03:30](https://www.youtube.com/watch?v=u825uxb7LnA&t=210s)** Uh, and finally, we know it as vibe coding today. Uh, it was a really interesting experience because it took a lot of effort to get just a few hundred lines of producible, uh, usable code out of the system, right?

**[03:41](https://www.youtube.com/watch?v=u825uxb7LnA&t=221s)** Wasn't a great, uh, experience. I was building in public, you know, a lot of nerves, but ultimately it did balloon into something bigger. Uh, these weren't just hacks. These were prototypes for what AI pair programming would become, and I still use a lot of that same technique today, uh, in tools like Cursor or Windsurf.

**[03:59](https://www.youtube.com/watch?v=u825uxb7LnA&t=239s)** Uh, at the end of the day, I developed one really useful utility called WebCat. It was a Python Azure Function that would scrape a webpage and bring back the contents for me.

**[04:10](https://www.youtube.com/watch?v=u825uxb7LnA&t=250s)** Why was this super useful? Well, and then paired with a custom GPT. Why was this super useful? Because the early ChatGPT-4 didn't have internet access. I was often copying webpages in, trying to chat with him, explore ideas.

**[04:22](https://www.youtube.com/watch?v=u825uxb7LnA&t=262s)** While, you know, it had this vast corpus of knowledge, it just wasn't very useful for the things I was trying to solve. So I made a utility to try and address that.

**[04:33](https://www.youtube.com/watch?v=u825uxb7LnA&t=273s)** Which then led on to, you know, deeper collaborative experiments. Uh, I ended up building my blog, aibuddy.software. Go check it out if you're interested. Uh, it's been running for a little over a year, probably about a year and four months now.

**[04:46](https://www.youtube.com/watch?v=u825uxb7LnA&t=286s)** Uh, and the idea was, can I work with AI to build this? Not that AI is super smart, and it's gonna give me all the answers, but, you know, kinda leaning into this collaborative essence, uh, that I was feeling along the way here.

**[04:59](https://www.youtube.com/watch?v=u825uxb7LnA&t=299s)** So I let it pick the platform using Ghost. Uh, I had a server to put it on already. You know, I didn't... I had some weird constraints. I didn't wanna use, like, Medium or other, you know, public services.

**[05:09](https://www.youtube.com/watch?v=u825uxb7LnA&t=309s)** I wanted to keep this low cost. So it gave me the instructions. I followed them. We together, the AI and myself, built a template, you know, that fit the need, and we started live streaming.

**[05:21](https://www.youtube.com/watch?v=u825uxb7LnA&t=321s)** Uh, again, I say we. Uh, I started live streaming while working with ChatGPT. Uh, I was using WebCat to pull in, you know, article snippets to talk about those in relation to ideas and have it help me build a blog around various concepts, and it's worked successfully.

**[05:38](https://www.youtube.com/watch?v=u825uxb7LnA&t=338s)** You know, I s- I have a very, um, I think, you know, pretty well-trafficked, uh, thought leadership blog. Uh, so I would say that's been awesome and successful.

**[05:49](https://www.youtube.com/watch?v=u825uxb7LnA&t=349s)** Which led me on to, you know, thinking about how can I make a bigger project? It's good it's- Kinda good for code at this point. It's definitely good at content generation.

**[05:59](https://www.youtube.com/watch?v=u825uxb7LnA&t=359s)** Uh, what else can I do? Can I make music? Now, I do have a background in music. Uh, I'm a trained pianist, so I, uh, I understand music theory and other things.

**[06:08](https://www.youtube.com/watch?v=u825uxb7LnA&t=368s)** Uh, but I wanted to produce a whole concept album. You know, I figured, hey, my cat, I like my cat, um, I like metal. Can I make a feline metal album?

**[06:16](https://www.youtube.com/watch?v=u825uxb7LnA&t=376s)** Uh, let's call it Mr. Fluffle's Reign of Tiny Terror. And the goal was just to produce something fun and silly, use multiple tools, use ChatGPT for the lyrics and the music composition, uh, image editing as well.

**[06:28](https://www.youtube.com/watch?v=u825uxb7LnA&t=388s)** Could I keep images relatively consistent across interactions? Uh, this was the first time that you could actually work with the Jet- ChatGPT image generation and ask it to refine.

**[06:39](https://www.youtube.com/watch?v=u825uxb7LnA&t=399s)** Prior to that, it'd been a lot like a slot machine. So, you know, there was new, uh, creative partnering prospects here, so I wanted to lean into those and understand them.

**[06:48](https://www.youtube.com/watch?v=u825uxb7LnA&t=408s)** And I'd done-- I thought I'd done everything to handicap this process, right? Like, it's, it's cat metal. Like, who's gonna be into cat metal? It's AI-generated. Like, am I gonna be able to produce anything of value, or is this gonna just be AI slop?

**[07:01](https://www.youtube.com/watch?v=u825uxb7LnA&t=421s)** Well, much to my surprise, I just uploaded the videos to YouTube, didn't let anyone know they were out there, and within a month, I had over three thousand views, which, you know, for feline cat metal AI-generated stuff seems pretty impressive.

**[07:15](https://www.youtube.com/watch?v=u825uxb7LnA&t=435s)** And what's even more impressive is I had a lot of likes, I had a lot of positive comments. I clearly was able to create something outside of just my own capabilities, uh, in assistance with AI that was of value, and people recognized the value.

**[07:30](https://www.youtube.com/watch?v=u825uxb7LnA&t=450s)** So this got me thinking. Huh. Okay. So it's working across a variety of things. I can create a single coherent concept. Uh, maybe there's, there's something here. Maybe I need to start looking for, um,

**[07:44](https://www.youtube.com/watch?v=u825uxb7LnA&t=464s)** other behaviors. So I decided, hey, you know, decision intelligence is a thing. It exists within the traditional or trad AI space. It's very useful for understanding how to work with AI systems where, you know, you need to make decisions.

**[07:58](https://www.youtube.com/watch?v=u825uxb7LnA&t=478s)** And I'm like, hey, I'm an engineer. I've been doing pair programming since the early 2000s. Like, you know, maybe these two things are kind of the secret sauce, so let me go, go looking there.

**[08:08](https://www.youtube.com/watch?v=u825uxb7LnA&t=488s)** Uh, I didn't know what else to look for either. So [laughs] I figured, like, a good jumping-off point, uh, can I-- could I go look for elements of decision intelligence, and could I go look for elements of pairing behavior?

**[08:20](https://www.youtube.com/watch?v=u825uxb7LnA&t=500s)** Well, sure. I broke out the vibe coding skills and built an analysis tool. I downloaded my ChatGPT history, and I started building a tool to pull out each chat history, run it through with a prompt to look for qualitative and quantitative metrics around decision intelligence, pairing behaviors.

**[08:39](https://www.youtube.com/watch?v=u825uxb7LnA&t=519s)** Um, you know, w- it-- was there this thing happening? You know, was there a concept in there that I could name, um, or was it just kinda me going, "Ah, yes, of course, you know, I'm, I'm doing these things.

**[08:50](https://www.youtube.com/watch?v=u825uxb7LnA&t=530s)** I know about them"? Now, I did end up writing a research paper on this. I wrote a twenty-one-page case study, uh, that outlines the technique, um, that outlines the prompts, that outlines, you know, the things I was looking for.

**[09:03](https://www.youtube.com/watch?v=u825uxb7LnA&t=543s)** It's all there on my AI Buddy site, um, /papers if you're interested. Uh, but it was a really neat experience. It really allowed me to kind of bridge the, the kind of, you know, business world with the academic world again.

**[09:16](https://www.youtube.com/watch?v=u825uxb7LnA&t=556s)** So what did I pull out? I pulled out something I'm calling the AI Decision Loop. I feel like, you know, at the initial stage, it was very academic. I was trying to make sure I checked all the boxes and had all these delineated phases.

**[09:29](https://www.youtube.com/watch?v=u825uxb7LnA&t=569s)** I would probably roll, roll it into a four-step process, which we'll talk about on the next slide. But the idea is that you frame the problem, right? You come with the problem and the context.

**[09:39](https://www.youtube.com/watch?v=u825uxb7LnA&t=579s)** Think of this as prompt engineering. It's the one place where I guess the hype makes sense. Uh, then you're gonna generate some outputs, maybe one, maybe many. Depends on what your prompt is.

**[09:51](https://www.youtube.com/watch?v=u825uxb7LnA&t=591s)** And here's where most people, I think, fall off. They don't really engage with the output. They kinda take it and carry on.

**[09:58](https://www.youtube.com/watch?v=u825uxb7LnA&t=598s)** But you really need to judge. You need to evaluate the quality and the fit. You know, if you a-extra level vigor- rigor, you can think about validating it. Maybe there's some external requirements you need to go through in a fine-tooth comb.

**[10:11](https://www.youtube.com/watch?v=u825uxb7LnA&t=611s)** So judge could kinda be asking it questions, validate would be some external validation, and then iterate, right? This isn't a once-off prompt and accept type scenario. What did it get right?

**[10:22](https://www.youtube.com/watch?v=u825uxb7LnA&t=622s)** What did it get wrong? What can you do to improve that experience, um, so that it starts getting more towards what you're looking for, you know? And then start it again.

**[10:31](https://www.youtube.com/watch?v=u825uxb7LnA&t=631s)** Frame it again, generate, judge, validate, iterate, and keep going through that cycle.

**[10:37](https://www.youtube.com/watch?v=u825uxb7LnA&t=637s)** I said there's a less academic version. I would like to think of this as kind of the nudge and iterate, uh, framework. So frame, generate, judge, iterate. Frame it up, generate some responses, evaluate those responses, and continue to prompt and nudge the model in such that it produces more and more reliable outputs.

**[10:56](https://www.youtube.com/watch?v=u825uxb7LnA&t=656s)** This is kinda what I found at the heart of my reliable interactions. Not every interaction followed this, not every interaction was good, but when I did, and I followed this frame, generate, judge, iterate framework, I tended to have much better, uh, outcomes.

**[11:13](https://www.youtube.com/watch?v=u825uxb7LnA&t=673s)** So that's all good. I've got a m- mechanic. I've done some exper- experimenting, but it still didn't explain why these things weren't, uh, you know, um, intelligent. So I did some more thinking and was like, "Okay, you know, I've done s- a lot of natural language processing work."

**[11:30](https://www.youtube.com/watch?v=u825uxb7LnA&t=690s)** Coherency is a concept that sits there. Starts to feel like it makes more sense. Some work, uh, by Anthropic had come out around feature, uh, superposition and concept circuits, along with a lot of other research I was reading at the time.

**[11:44](https://www.youtube.com/watch?v=u825uxb7LnA&t=704s)** And I was like, "Hmm, you know, maybe this is a, a coherence theory, you know. What, what would that look like? How would I actually explain what's happening inside the machine to achieve these outcomes if it's not thinking?"

**[11:58](https://www.youtube.com/watch?v=u825uxb7LnA&t=718s)** And I think the idea here is that, you know, it's-- coherence is a system property. It's not a cognitive one. It's a pre-cognitive one. It's the, it's the infrastructure that thought navigates.

**[12:09](https://www.youtube.com/watch?v=u825uxb7LnA&t=729s)** My thoughts particularly. I'm giving it to the infrastructure of the machine.

**[12:16](https://www.youtube.com/watch?v=u825uxb7LnA&t=736s)** So what is coherence? Let's talk about that briefly. Um, so for me, coherence has, you know, four key properties. It's relevant. It means the model's output feels topical, connected, and purposeful to the conversation.

**[12:32](https://www.youtube.com/watch?v=u825uxb7LnA&t=752s)** It's consistent. The model maintains, uh, a, you know, a singular tone, terminology, and structure across multiple turns. So if on like the tenth time I'm having a response with the chatbot, it still knows that MCP is Model Context Protocol.

**[12:48](https://www.youtube.com/watch?v=u825uxb7LnA&t=768s)** It's not something else. Uh, and I think the single most important property of this is stability, right? The model's, uh, able to withstand, uh, pressure. So you can question it about its outcome or, you know, give it a competing theory or, you know, whatever you're gonna do to kind of judge what's happening there.

**[13:07](https://www.youtube.com/watch?v=u825uxb7LnA&t=787s)** It doesn't fall down. It doesn't collapse under that interrogation. It maybe firms up or s- course corrects. I feel that's a lot of what was missing from the Chat 3.5-- GPT-3.5 days and other earlier models.

**[13:21](https://www.youtube.com/watch?v=u825uxb7LnA&t=801s)** Uh, and most intriguingly, it's an emergent property. Uh, we see this specifically, uh, an example would be GPT-4.0 has never been trained to detect swine disease, uh, yet it can diagnose that through what I'm calling coherent pattern alignment.

**[13:35](https://www.youtube.com/watch?v=u825uxb7LnA&t=815s)** We see the same thing with certain types of cancer diagnosis, diagnosis. It's able to pick up that pattern before we can even see that there's a pattern there, um, to be detected.

**[13:48](https://www.youtube.com/watch?v=u825uxb7LnA&t=828s)** So how does this operate? So talking about coherence in the machine, let's get into some of the mechanics here. Um, so typically, we think of neural networks as storing, uh, a concept in a single neuron.

**[14:00](https://www.youtube.com/watch?v=u825uxb7LnA&t=840s)** So a neuron holds on to cat, and it knows that when it encounters a cat, that's the neuron that's supposed to light up.

**[14:07](https://www.youtube.com/watch?v=u825uxb7LnA&t=847s)** Well, some research by Anthropic is saying that in these large language models, that's not exactly the case. There's something called superposition that allows the network to represent these complex ideas with fewer parameters, kind of packing more nuance into the same space.

**[14:23](https://www.youtube.com/watch?v=u825uxb7LnA&t=863s)** And as the context accumulates, the network teases apart the relevant meaning and collapses that ambiguity into a coherent output. So cat, for example, it might store feline, pet, animal, right, across a few different neurons.

**[14:36](https://www.youtube.com/watch?v=u825uxb7LnA&t=876s)** And those neurons could also store the essence of a dog, a canine pet animal, a- and so forth. Like an idea isn't distributed just across a set of neurons.

**[14:46](https://www.youtube.com/watch?v=u825uxb7LnA&t=886s)** A set of neurons can hold multiple ideas as well.

**[14:50](https://www.youtube.com/watch?v=u825uxb7LnA&t=890s)** So meaning isn't retrieved, it's constructed on demand from distributed sparks of possibility, okay? Think of it this way. Your prompt is a force vector. Prompts act, uh, with a directional force in the high-dimensional latent space that A- AI model operates in.

**[15:08](https://www.youtube.com/watch?v=u825uxb7LnA&t=908s)** Each prompt sets a specific direction which the AI then aligns patterns to. So the concept of a cat or a dog kinda wears grooves in that latent space, and it'll generally follow that space.

**[15:21](https://www.youtube.com/watch?v=u825uxb7LnA&t=921s)** Uh, Anthropic's Tracing Thoughts, uh, Ethan Mollick's got some thoughts here. Stanford's CRFM, uh, also has some thoughts here. There's a lot of research to kind of, I think, justify this perspective that, um, you know, prompts are force vectors navigating latent space.

**[15:39](https://www.youtube.com/watch?v=u825uxb7LnA&t=939s)** Okay, so if they're force vectors navigating latent space, how does that actually happen? Well, when you prompt a model, you're gonna give it some external context. You're gonna give it the prompt, the question, the thing you're trying to figure out, uh, and it's gonna go into the latent space.

**[15:53](https://www.youtube.com/watch?v=u825uxb7LnA&t=953s)** So let's say we got storytelling and freedom here. You know, these are conceptual clouds. They're gonna light up around that idea at execution, at inference time.

**[16:04](https://www.youtube.com/watch?v=u825uxb7LnA&t=964s)** So it-- You know, some parts of the model are better at these things. Storytelling's obviously encoded in one region, freedom in another, uh, you know, maybe everything it knows about household pets in a, in a third.

**[16:15](https://www.youtube.com/watch?v=u825uxb7LnA&t=975s)** Um, and they only light up when they're needed. Um, so they're not pre-wired. They emerge during training, but these specialized patterns, uh, activate when the context calls for them.

**[16:25](https://www.youtube.com/watch?v=u825uxb7LnA&t=985s)** So let's say storytelling and pets. Now, it's not gonna always over-- cross over on the same like set of concepts, right? Like maybe I'm, I'm a little more detailed about the type of pet.

**[16:37](https://www.youtube.com/watch?v=u825uxb7LnA&t=997s)** Maybe it's a bird, and I'm telling a lot of detail about the bird, um, but I still want it to tell me a short story. So it's gonna merge those two concepts into a new idea.

**[16:46](https://www.youtube.com/watch?v=u825uxb7LnA&t=1006s)** That force vector's gonna cause something new to emerge, uh, based on the sub networks that light up.

**[16:54](https://www.youtube.com/watch?v=u825uxb7LnA&t=1014s)** Not just retained compressed information. So what does this lead to? Well, this leads to a new kind of utility. Uh, most theories focus on compression, how efficient models store and retrieve knowledge, but I think the real value of LLMs is in their ability to recreate, uh, the essence of an idea, to take multiple essences and to create

**[17:16](https://www.youtube.com/watch?v=u825uxb7LnA&t=1036s)** something new. Uh, so this is why when they hallucinate, it still feels correct. They're, they're creating a compelling pattern. They're not fact, fact-checking. They're not being intelligent. But that essence reconstruction, there's a lot of utility in there.

**[17:32](https://www.youtube.com/watch?v=u825uxb7LnA&t=1052s)** So what does this mean from an engineering standpoint? Well, we gotta frame systems as coherent, not intelligent. And when we do that, we start to see things slightly differently.

**[17:42](https://www.youtube.com/watch?v=u825uxb7LnA&t=1062s)** The first thing that we're gonna see differently here is that hallucinations are an indicator of coherence. It will fill in the gaps if you don't give it enough information not to.

**[17:51](https://www.youtube.com/watch?v=u825uxb7LnA&t=1071s)** Um, you know, models hallucinate, generally hallucinate on the same type of prompt in predictable ways following an internal logic and coherency vectors. Uh, I see it as a system feature.

**[18:02](https://www.youtube.com/watch?v=u825uxb7LnA&t=1082s)** It's kind of an emergent behavior of this emergent behavior, uh, less a bug of the system. It's trying to complete the pattern.

**[18:10](https://www.youtube.com/watch?v=u825uxb7LnA&t=1090s)** How do we fix that? Well, we all know RAG, right? Retrieval-augmented generation. So we think about those RAG fragments as factual anchors, right? And if they get large enough, there's enough contextual gravity there, it's gonna really pull that concept in the right direction.

**[18:25](https://www.youtube.com/watch?v=u825uxb7LnA&t=1105s)** Uh, think of it as the structural scaffolding that shapes how coherency unfolds. It's the, it's the infrastructure for thought. I take my thought, my, uh, intent, and I give it to the machine to navigate that latent space with.

**[18:41](https://www.youtube.com/watch?v=u825uxb7LnA&t=1121s)** Another way to think about this is my three-layer model. We've got layer one, the latent space. That's the internal model structure, concepts, weights, activations. It's just sitting there. Layer two is the execution layer, the tools, the APIs, and the retrieval mechanisms.

**[18:55](https://www.youtube.com/watch?v=u825uxb7LnA&t=1135s)** Its goal is to bring extra context for layer one. And layer three is the conversational interface. That's where the intent passes from me, the thought passes from me to the machine.

**[19:06](https://www.youtube.com/watch?v=u825uxb7LnA&t=1146s)** Uh, there's grounding and human intent, um, that need to come through for layers one and two to be of value, to be actionable.

**[19:16](https://www.youtube.com/watch?v=u825uxb7LnA&t=1156s)** So how do we actually build for coherence, not intelligence? Think of prompting as interfaces. They're not once-off. They're a component in the system. Uh, you know, RAG to ground as coherency anchors to steer the generation.

**[19:30](https://www.youtube.com/watch?v=u825uxb7LnA&t=1170s)** Dense, relevant context works like gravity, pulling output towards a reality.

**[19:35](https://www.youtube.com/watch?v=u825uxb7LnA&t=1175s)** Design for emergence, not control. It's not deterministic. You know, build around that frame, generate, judge, iterate loop. Avoid fragile chains. Long reasoning chains often break coherency. Keep structure, uh, keep your chains modular and reinforce the context at each point.

**[19:53](https://www.youtube.com/watch?v=u825uxb7LnA&t=1193s)** And watch for breakdowns in tone, structure, or flow. They're early signs that the model's losing its grip on context. It needs to be brought back. Use that as a jumping-in point to kinda debug that part of the system.

**[20:04](https://www.youtube.com/watch?v=u825uxb7LnA&t=1204s)** Maybe it means adjusting your, uh, you know, chunk size in your vector DB. Maybe it means bringing in other tools outside of just a vector database to help that problem.

**[20:16](https://www.youtube.com/watch?v=u825uxb7LnA&t=1216s)** So in the end, I like to think of LLMs as a high-dimensional mirror. We're not talking to a thinker. We're standing in front of a mirror with 8,001 dimensions.

**[20:25](https://www.youtube.com/watch?v=u825uxb7LnA&t=1225s)** The machine doesn't understand you. It resonates with you through structure, not thought. Sometimes what it reflects back is sharper than what you gave it. LLMs are not intelligent. They're coherent, and that's their superpower.

**[20:38](https://www.youtube.com/watch?v=u825uxb7LnA&t=1238s)** The magic happens in the collaborative dance. So stop chasing intelligence and start designing for structured resonance.
