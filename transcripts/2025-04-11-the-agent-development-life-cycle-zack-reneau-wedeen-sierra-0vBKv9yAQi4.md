---
title: "The Agent Development Life Cycle — Zack Reneau-Wedeen, Sierra"
video_id: "0vBKv9yAQi4"
url: "https://www.youtube.com/watch?v=0vBKv9yAQi4"
upload_date: "2025-04-11"
date_precision: "exact"
duration: "18:40"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3405
---

# The Agent Development Life Cycle — Zack Reneau-Wedeen, Sierra

[Watch on YouTube](https://www.youtube.com/watch?v=0vBKv9yAQi4) · uploaded 2025-04-11 · 18:40 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/0vBKv9yAQi4-agent-development-life-cycle))

## Transcript

**[00:00](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=0s)** [on-hold music] Hey everyone, uh, my name is Zack Reneau-Wedeen.

**[00:19](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=19s)** Uh, I'm gonna be telling a few stories, and hopefully will leave you all entertained and with an idea of how we build agents and improve them at Sierra.

**[00:28](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=28s)** So, in a nutshell, Sierra is the conversational AI platform for businesses. And just poll of the room, out of curiosity, how many people have heard of Sierra?

**[00:38](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=38s)** So most of the room, but not all. If you've heard of us, you probably associate us with, uh, chat experiences and perhaps with customer service. And that's a lot of what we do.

**[00:49](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=49s)** Uh, but I would say that we're kinda broadening out in both cases. Uh, probably by the end of this year, most of our interactions will be over the phone.

**[00:56](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=56s)** Um, so that's already a big area for us. And we'll also have a lot more touch points. We have a lot of customers, uh, which I'll show today, who are using us for, um, sales, for subscription management, for product recommendations, kind of all pieces of the customer experience.

**[01:11](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=71s)** I noticed yesterday-- Were a lot of people here yesterday? Some people. So it was funny to watch. People were reflecting on, you know, how much has happened in AI, and they had these timelines, and they went way back in time.

**[01:23](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=83s)** And so Colin from Augment Code went all the way back to twenty twenty-three. Uh, Waseem from Writer was talking about purpose-built models and went all the way back to twenty twenty.

**[01:34](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=94s)** And Grace from Lux Capital went even further. She went back to twenty nineteen. Although if you zoom in, you can see actually the first thing here is still from twenty twenty.

**[01:44](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=104s)** So everyone was reflecting on ancient history in AI, and it was all this decade. So I'm gonna zoom back even further, twenty sixteen in the AI caves. [laughing]

**[01:56](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=116s)** And I know, uh, what you're thinking. You know, AI goes back to the seventies and all that, but it definitely felt like the caves in twenty sixteen. Uh, I know because if you zoom in on the bottom right, you can see I'm actually down there.

**[02:07](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=127s)** I was working at Google, uh, with a bunch of amazing computer vision engineers and, uh, what that meant in twenty sixteen is we were really trying to help computers understand the difference between Chihuahuas and blueberry muffins. [laughing]

**[02:22](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=142s)** And, you know, it's not actually that simple. Uh, it's not just Chihuahuas and blueberry muffins. You know, it's dogs and bagels- [laughing] ... dogs and mops- [laughing] ... and of course, dogs and fried chicken. [laughing]

**[02:36](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=156s)** And so in other words, what we were doing is we were building the first version of Google Lens. Um, and at this time, I lived in New York City.

**[02:43](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=163s)** I was in the [REDACTED:location], and I had about a thirty-minute walk to work. And on my walk, I would see a bunch of stuff. New York's one of the greatest walking cities in the world.

**[02:50](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=170s)** And I would say, "What's going on there? What are they even doing?" Or, "Oh, I wonder if that bookstore is nice." Or, "I wonder if this restaurant is tasty."

**[02:59](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=179s)** Or, "Oh my goodness, look at that dog." Uh, and so there were also a bunch of flowers on the walk. At this time, Google Lens was in its infancy, and one of the very few things that computer vision models were actually good at that had some consumer application was identifying plants.

**[03:14](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=194s)** You might still know this today. It's kind of in the, you know, is that bug poisonous category. And so I'd ask questions on the walk like, you know, can it tell the color of the plant in addition to the species, or what's that?

**[03:25](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=205s)** What type of fern or, or palm is that? And there's a bunch of flower shops on this walk, so I'd even walk in. These are all actually photos from twenty sixteen from my walks to work, and I would go in and test them all out.

**[03:38](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=218s)** And as you can imagine, you know, sometimes it was accurate, and sometimes, you know, it wasn't necessarily wrong, but it wasn't really on the nose either. And so it felt like a slot machine, and I think everyone here who's building with AI can probably understand that feeling of, ugh, it worked five times in a row.

**[03:56](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=236s)** Why didn't it work the sixth time? Whether it's the nondeterminism of the inputs or the nondeterminism of the outputs, that's just part of what it means to be building with AI.

**[04:06](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=246s)** So let's fast-forward a bit to present day.

**[04:09](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=249s)** Google Lens, you can not only search what you see, you can also shop what you see. You can do this on Google Images, on YouTube, you can do it with your camera.

**[04:17](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=257s)** You can translate non-Latin character sets into English, so you can read the washing machine in Tokyo and actually figure out what settings in your Airbnb you should use. You can do your math homework.

**[04:27](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=267s)** I'm a little bit too old to have benefited from this, but apparently it's a brave new world out there for the kids. And of course, uh, this is from the Google Lens homepage.

**[04:36](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=276s)** You can still identify flowers. So this is all very mind-blowing. But in my opinion, it comes down to consistent step-by-step iteration over a decade. And when we think about what drives this, we're all engineers in the room, we understand that you need a process to iteratively improve, to get better without also getting worse.

**[04:56](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=296s)** And this, over time, has kinda been considered software development lifecycle. How do you continuously improve? How do you implement, test, maintain, analyze, design, and go through this as many times as you can?

**[05:10](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=310s)** Let's rewind a bit more. Twenty twelve. The AI caves, you know, the drawings are a little bit less sophisticated. I'm not there yet. Uh, I've been ablated. And I pulled some headlines from around this time.

**[05:21](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=321s)** You can see this is, uh, around when Google Brain was watching cat videos and identifying them on YouTube, and it was a big breakthrough. I don't know if anyone remembers how big this model was.

**[05:32](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=332s)** It was about a billion parameters. And this was a huge breakthrough. If you think today, the frontier models are about a trillion parameters. So it was one one-thousandth. It was as if this whole room had like a quarter of a person in it.

**[05:45](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=345s)** And so, uh, it was still very impressive at the time. There was also a theory, you know, everyone thought computers would be limited in terms of what they can achieve.

**[05:53](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=353s)** I think this is a less popular theory today. What I'm trying to say is it was a long time ago. [laughing]

**[06:03](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=363s)** This is also around the time that Marc Andreessen published his famous essay that said, "Software is eating the world." And that took a lot of people by storm. If you looked at Stanford University on campus, you would've seen some early-stage startups forming on the lawn.

**[06:17](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=377s)** Does anyone know which startups I'm talking about? You can call it out.

**[06:26](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=386s)** Okay. You might be thinking Snapchat. Uh, not that one. I did actually hear DoorDash in the back. Very good guess. Not that one either. Of course, I'm ta- you look like stylish people, so I, I think you'll know what I'm talking about.

**[06:40](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=400s)** I'm talking about Chubbies. [laughing] Chubbies had a contrarian idea that was also right, which was not only is software eating the world- [laughing] ... but teeny shorts for men are also going to take over.

**[06:53](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=413s)** And, uh, as I mentioned, they were correct, which you can see here, and you can also see here. [laughing]

**[07:00](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=420s)** Fast-forward to twenty- twenty-four. Uh, Kit Garton, SVP of s- commercial at Chubbies, we were fortunate enough to host her in Sierra's office. And Chubbies has had an amazing brand since they were founded, and they've always been on the forefront of customer experience.

**[07:15](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=435s)** They've always been thinking about how to level up and how to make the experience more fun and better for their customers. And so it clicked immediately for Kit, that the same way you needed a website in nineteen ninety-five, the same way your business needed a social profile and a mobile app this millennium, in twenty twenty-five, you need

**[07:33](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=453s)** an AI agent to represent your business and to help your customers.

**[07:38](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=458s)** So Kit and Chubbies partnered with Sierra. We came up with an AI agent, which is affectionately called Duncan Smothers. First and foremost, he's incredibly capable, but almost as importantly, he's always down to clown. [laughing]

**[07:55](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=475s)** Duncan Smothers is on the Chubbies website and can help you with a variety of cases. I got permission from Kit to show some of these conversations to you today, so you can see what some of the Sierra interactions look like under the hood and some of the things that these agents are capable of.

**[08:10](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=490s)** So on the left here, you have a customer asking a question about sizing and fit. Duncan is able to empathetically help them while asking questions like, "What's your waist size?"

**[08:20](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=500s)** And offer product recommendations. At the end, he gets a thumbs-up from the customer. Another example, another thumbs-up. This is inventory tracking. Duncan can tell what's in stock and help customers choose new items.

**[08:35](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=515s)** And then finally, package tracking and refunds. So more customer love. Uh, in this case, the Duncan is able to inform the customer, "Actually, there's a couple different tracking numbers for your order."

**[08:46](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=526s)** And in the second case, issue a refund. And so when we talk about autonomous agents, agents actually taking action, not just answering questions, this is what we're talking about.

**[08:56](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=536s)** And the results for Chubbies have been, they're able to help more customers more quickly and with higher satisfaction. The way that we get to this is because we believe at Sierra that every agent is a product.

**[09:08](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=548s)** That means that you can't just drag and drop a bunch of boxes. You need a fully featured developer platform. You need a fully featured customer experience operations platform in order to work on this the same way you would work on your mobile app, the same way that you would work on your website if you want the best

**[09:23](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=563s)** results. And so when Chubbies is partnering with Sierra, it's not just using the product, it's actually partnering with our team. And so we have dedicated agent engineering and agent product management functions that you can think of sort of as forward deployed with our customers, working closely with Kit and her team on a daily basis.

**[09:43](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=583s)** By the way, remember that face that you just saw on the last slide? Were any-- Was anyone here at the AI Engineering World's Fair, uh, back in June? Whoop.

**[09:55](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=595s)** Whoop. Nice. Got some whoops from the audience. Uh, so I know Ben was there. He's up there on stage introducing everyone, and the energy was electric. You can see the crowd is packed.

**[10:04](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=604s)** When I got there, the first thing I did was I sat down at the Deepgram workshop. This was the, uh, about three months into me building voice agents at Sierra, and I was very interested in what Deepgram had to say.

**[10:17](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=617s)** What did they think of the latest multimodal models? How are they handling latency? How are they handling tone and phrasing? All of these problems that were new at the time.

**[10:24](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=624s)** And I sat down next to a man named Sean. And Sean and I were nerding out about how to increase the speed of our developer loop by using the say command on Mac, and then using a program called Loopback in order to pipe that into the browser so that we didn't have to wear headphones and talk and

**[10:39](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=639s)** look awkward in the office. Sean gave me his contact info. He was interested in Sierra. And a few months later, uh, there we are working together in the office.

**[10:49](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=649s)** So when I told our company and our founders, "Hey, I'm going to the AI summit. Uh, you know, I hope it's as productive as the last one. I'm excited to learn."

**[10:58](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=658s)** They said, "Go find more Seans." [laughing] So I'm hopeful that people in the audience will say hi after this. Uh, whether or not you're interested in working at Sierra, I'm interested in meeting you.

**[11:08](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=668s)** And so, uh, I'm, I hope to meet you later today.

**[11:12](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=672s)** Anyway, back to Duncan Smothers. The point of the Software Development Life Cycle, the point of our agent engineering team, is that even if Duncan is not perfect today, he should be getting better every single day.

**[11:24](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=684s)** And so what we did is we sought out to build something like the Software Development cycle, borrowing as many concepts as we could and inventing new ones where we needed to.

**[11:33](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=693s)** The issue is that large language models are like building on top of a foundation of Jell-O. [laughing] And so you can't just take everything out of the box and have it just work.

**[11:42](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=702s)** While traditional software is deterministic, fast, cheap, rigid, and g-- and governed by if statements that always follow logic, large language models can be non-deterministic, they can be slow, they can be expensive to run.

**[11:55](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=715s)** They're very flexible, though. They are creative. They can reason through problems. And so we wanted to create a methodology that takes advantage of all the strengths of large language models, and then also is able to invoke traditional software where it's helpful.

**[12:10](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=730s)** And that brings me to slide seventy-eight. The Agent Development Life Cycle. So at Sierra, this is the process by which we build and improve AI agents.

**[12:23](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=743s)** You might be thinking about it like, "Oh, that looks kinda like the software development life cycle." And I think the devil is in the detail, so I'm going to dive in a little bit.

**[12:31](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=751s)** It's not that these are revolutionary or innovative concepts, it's that each one of them involves iterative refinement with customers in production to make it as productive and as bulletproof as possible.

**[12:44](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=764s)** So if we dig into quality assurance, for example, if you work at one of your customer-- one of our customer companies, you have access to Sierra's Experience Manager. What that means is that you can dive in and look at every conversation, and you can look at high-level reports of how is the agent performing in real time.

**[13:01](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=781s)** You can provide feedback. So for example, if Duncan Smothers has incorrect inventory, maybe it made one API call to one warehouse, but it didn't make all the API calls that it needed to, or one of them timed out, whatever it may be.

**[13:15](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=795s)** You can report this issue. It then will lead to an issue being filed, which leads to a test being created, and then once that test is passing, we can make a new release.

**[13:25](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=805s)** And over the course of time, a Sierra agent will go from having a handful of tests at launch to hundreds and then thousands of tests as it improves.

**[13:34](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=814s)** Another example here is it's not always that the agent is making a mistake. Sometimes there's an opportunity to go above and beyond. Uh, Chubbies actually has-- each of its agents have a budget in order to delight customers.

**[13:46](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=826s)** And so in this case, Duncan Smothers could actually, you know, DoorDash the shorts from a retail location if they're not available online.

**[13:55](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=835s)** So this is the agent development cy- life cycle at work. But the thing is, a year ago, we were doing this all manually. This was kind of early on in, in, in the history of Sierra, and we were learning what works at each of these stages.

**[14:10](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=850s)** And with the, uh, improvements to AI, we're actually able to add AI to each part of this life cycle and speed up the improvements in the present day.

**[14:22](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=862s)** But it's bigger than just Duncan. The agent development life cycle is more effective the larger the customer is. And while Duncan handles hundreds of thousands of requests, we have customers that are doing tens of millions.

**[14:34](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=874s)** So the more valuable the velocity and change management are when you're that big.

**[14:41](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=881s)** And the change also comes from everywhere. It's not just that, oh, there's an issue with the agent, and we need to improve it. There's tons of stuff going on outside.

**[14:49](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=889s)** There's all those graphs at the beginning of this presentation showing how fast our space is moving. You have models being upgraded, you have new paradigms like reasoning models, you have multimodality, and more and more.

**[15:02](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=902s)** When we think about how these impact the agent development life cycle, reasoning models are a force multiplier toward each step. We're actually able to be more effective applying AI to development, to testing, to QA, and every step in between.

**[15:17](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=917s)** Now, another one that's near and dear to my heart, I mentioned the Deepgram workshop eight months ago, which was an accelerant, uh, in my understanding of the voice landscape, is building for voice.

**[15:27](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=927s)** And I started working on this about a year ago. Uh, and in October, we were able to launch Voice generally available at Sierra. One of our large customers that has benefited from the agent development life cycle that has, you know, tens of millions of customers in the United States is SiriusXM.

**[15:45](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=945s)** And with Sierra's voice capabilities, they're able to pick up the phone right away every time to answer their customers.

**[15:52](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=952s)** The way that we think about voice, I think, is similar to the way that we think about web development today. If you remember, ten, fifteen years ago, a lot of websites were, you know, m.website.com.

**[16:06](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=966s)** You had two separate websites for mobile phones and for desktops. And then we graduated to responsive design. And this is how we think about our AI agents at Sierra too.

**[16:16](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=976s)** Under the hood, it's the same platform, it's the same agent code, but it's able to be responsive to whatever channel someone reaches out in and whatever modality you're operating in.

**[16:26](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=986s)** Of course, you can still customize the same way you might have a different layout. You can still have different phrasing. You can still parallelize requests to achieve lower latency.

**[16:36](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=996s)** But it basically just works out of the box.

**[16:40](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=1000s)** I'll close with a few thoughts. This is something I've been thinking about a lot lately. One of the most fascinating and fun parts about building with AI is that large language models remind us of ourselves.

**[16:52](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=1012s)** In short, they're unpredictable, they're slow, and they're not that great at math. [laughing]

**[17:00](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=1020s)** But also, it allows us to be great designers by having empathy in a way that we probably couldn't ever before with computers. And so you can actually put yourself in the shoes of the robot.

**[17:13](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=1033s)** You can put yourself in the, I don't know, primordial soup of the Jell-O. And you can think about what it would mean to actually build a good experience. And as someone who's building voice agents, and a bunch of you I bet in the audience are, I know there's kind of this thought on, are these multimodal agents the

**[17:30](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=1050s)** real deal? You know, should I just kind of wire everything together and hope it works? And the question I've been asking myself a lot lately, and what our results have kind of shown us is, you know, how would you do if someone just passed you transcribed text of your conversation partner with a few hundred milliseconds of delay,

**[17:47](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=1067s)** and then you had to respond on the spot? And so what we're building at Sierra is much more robust and very exciting to me, and I hope to talk to you all about it.

**[17:56](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=1076s)** I think on my badge it says, "Voice-to-voice models is the thing that I'm excited about." Uh, and so here is kind of a sense of the robustness and the richness of what you can create when you let large language models have the same inputs and same experiences that humans have.

**[18:12](https://www.youtube.com/watch?v=0vBKv9yAQi4&t=1092s)** Um, and so, uh, thank you for your time today. I look forward to a lot of engaging discussions, and, uh, it's great to talk to you all. [clapping] [upbeat music]
