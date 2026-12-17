---
title: "The era of unbounded products: Designing for Multimodal IO: Ben Hylak"
video_id: "5nOLb27hQ5w"
url: "https://www.youtube.com/watch?v=5nOLb27hQ5w"
upload_date: "2024-09-25"
date_precision: "exact"
duration: "20:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3248
---

# The era of unbounded products: Designing for Multimodal IO: Ben Hylak

[Watch on YouTube](https://www.youtube.com/watch?v=5nOLb27hQ5w) · uploaded 2024-09-25 · 20:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/5nOLb27hQ5w-era-unbounded-products-designing-multimodal-i-o))

## Transcript

**[00:00](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=0s)** [upbeat music] I'm so excited to be here with you guys today at I think what is, uh, probably the coolest, uh, AI conference,

**[00:21](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=21s)** uh, in the world at such an exciting, exciting time in history, I think, especially for AI products. Um,

**[00:29](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=29s)** if you don't already know me from either demos on Twitter or sometimes probably ill-advised spicy takes on Twitter, uh, my name is Ben Hylak, and, uh, I'm the founder of Dawn.

**[00:44](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=44s)** So at Dawn, we help some of the best companies in the world, everyone from GitHub to Can of Soup, build better,

**[00:57](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=57s)** more predictable AI products. My entire life, I've been

**[01:05](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=65s)** like really obsessed with building and designing unbounded products. So unbounded products are products that transcend the, uh, the, the mouse, the monitor in some way, right?

**[01:21](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=81s)** So for me, that started with robotics, uh, when I was-- I think the first one was when I was in eighth grade. Uh, eventually rockets, uh, at SpaceX. So these are very, [chuckles] these are very unbounded products, right?

**[01:36](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=96s)** Um, and then most recently, uh, I was on the design team for the Apple Vision Pro for four years. So we designed the first version of visionOS.

**[01:52](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=112s)** I think that AI makes products less bounded than they've ever been, right? You can type, you can talk, you can show images or show video, just like we just saw.

**[02:10](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=130s)** You can also sort of plead, you can bargain, you can confide, right? These are very interesting sort of input modalities. And this unboundedness

**[02:23](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=143s)** often makes products unpredictable, right? Confusing, hard to understand.

**[02:30](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=150s)** Users assume your product can do things that it can't. They try to do those things, doesn't work,

**[02:39](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=159s)** and they walk away thinking that it can't even do the things that it can.

**[02:45](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=165s)** When you talk to people, and specifically people that are not in this room, how they use ChatGPT, how they learn how to use it,

**[02:54](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=174s)** it's often word of mouth, right? So they hear one of their friends say that they used it for travel planning, and then they go use it for travel planning.

**[03:03](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=183s)** A lot of us, a lot of us in this room, especially like people that are more technical, we often learn through trial and error, right? So we just keep trying, keep trying.

**[03:11](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=191s)** We keep trying because we know that these models are good, right? We know that it's impressive. Um, but a lot of people are not. [chuckles] They don't do the trial and error thing, right?

**[03:18](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=198s)** So they try it once. Eh, it doesn't work. Uh, they don't try again.

**[03:24](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=204s)** And so this talk is about making good AI products.

**[03:30](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=210s)** And to that end, I'm gonna cover just three things.

**[03:35](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=215s)** So those three things are the past, right? So how have products become more unbounded, and what has worked for unbounded products in the past?

**[03:45](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=225s)** The present, which is AI products today. What are sort of good design patterns and bad design patterns? And then the third point is gonna be the future, right? So again, just three things, just the past, the present, and the future.

**[04:01](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=241s)** Easy. So we're gonna start with the past.

**[04:07](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=247s)** So most software that we use lives on a screen, right? And you use it just by typing-- Sorry, you use it primarily by swiping, clicking, and tapping, right? Uh, when you click something, whatever the developer expected to happen is what happens, depending on how good of a developer you are.

**[04:31](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=271s)** It's easy for users to understand what your app can do. They look, they see the buttons, they get it. It's also very easy for you to understand what your users are doing.

**[04:41](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=281s)** You just add a Amplitude or Mixpanel call on a button press. You see what they did.

**[04:47](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=287s)** So if you think about one of the biggest changes to this, uh, previous to the last two years was multi-touch, right?

**[04:57](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=297s)** And this is just like instead of one pointer, you have two. But just by adding that second pointer, you get relative distance, you get rotation, right? And just this one little change like largely made the smartphone possible, right?

**[05:12](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=312s)** Like, m- largely made it easy to use a screen that is that small.

**[05:17](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=317s)** And now it's just getting crazy, right? It's like we have unbounded products everywhere. Products are so unbounded. You have software, you know, just freely roaming the streets of San Francisco, getting attacked by fiery mobs, right?

**[05:28](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=328s)** So this is getting crazy. Um, and so I wanna talk a little bit about just one unbounded product that's--

**[05:38](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=338s)** I got to work on, uh, which is the Vision Pro. And what I wanna talk about is just three lessons that we learned while we were designing it, lessons that I think aren't as intuitive looking from the outside in.

**[05:54](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=354s)** So I think that unbounded products are often defined by this what if question. Like,

**[06:00](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=360s)** when we were starting-

**[06:03](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=363s)** It's like users get themselves into the craziest situations. So something as simple as, oh, well, what if someone's in the living room and then they move to the bedroom and they lay down on their bed, right?

**[06:11](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=371s)** What should happen to your apps? If you're designing macOS that's on a laptop, you don't have to worry about that, but that's something we had to think about, and there's hundreds of more questions like this, right?

**[06:22](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=382s)** What if someone's on a plane? What if someone's next to their friend? What if someone has a, a, a disability of some sort, right? Like, uh, they cannot move.

**[06:30](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=390s)** They can't move their neck. They're bedridden. So all of these what-ifs, and I think this is again what defines unbounded products, right? A-all of us that are building AI products, we're constantly thinking, you know, oh, like, what if someone puts in this?

**[06:42](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=402s)** What if someone puts in that? And there's evals, et cetera, et cetera.

**[06:47](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=407s)** And so without structure, you just have chaos, right? You have a blank slate. You have all these what-ifs. Um, infinite world of possibilities. And so it's really on us as product designers to add structure, and structure is what creates clarity.

**[07:04](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=424s)** So again, I wanna talk about three ways we added structure. The first was highlighting what matters and doing it really fast. So the first thing you see in visionOS is a home screen.

**[07:16](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=436s)** It has apps, it has people, and it has environments. So those are the things that we think matter when you're using visionOS.

**[07:25](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=445s)** So they're the first thing you see. Might not sound that novel, and it's not. In a [laughs] lot of ways, it's the same thing that happens on your iPhone. But when you compare it to VR products that came before,

**[07:38](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=458s)** it's very hard to understand how you're actually... You know, what is this thing good for when you look at this menu?

**[07:46](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=466s)** The second point is hierarchy. H-hierarchy is what gives unbounded products a shape and a purpose, right? It's what helps users understand what it's good for, what they should use it for.

**[08:03](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=483s)** So again, we have the home menu. That's kind of where everything starts and ends for visionOS.

**[08:09](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=489s)** We have windows. They have bounds. You can resize them and move them.

**[08:18](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=498s)** And any individual window can go full screen, right? So that was our hierarchy.

**[08:24](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=504s)** The last point, which is really important, and I think the easiest way to make u-unbounded products feel familiar is-- Sorry, intuitive. I got ahead of myself. It's familiar. Familiarity.

**[08:38](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=518s)** Uh, it was something we hit [laughs] when we were building Dawn. Our first kind of prototype was this star cluster thing that you could explore. It was really fun. Um, nowadays it looks a lot more like this, which are, you know, tables, and we have graphs and examples.

**[08:54](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=534s)** Again, it's just structure, clarity. And I think that it's no accident that, you know, the TV app on visionOS looks a lot [laughs] like the TV app on tvOS, right?

**[09:09](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=549s)** It's not an accident. It wasn't laziness. Uh, when people are sort of in uncharted territory, you wanna give them as many signs as home-- signs of home as possible.

**[09:22](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=562s)** Same thing for Control Center, right? When people see visionOS, they already know how to use it.

**[09:29](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=569s)** So again, these three points: highlighting what matters, bringing that to the forefront,

**[09:37](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=577s)** establishing hierarchy, and then leveraging familiarity. All right.

**[09:45](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=585s)** And so that was the past. Now we're gonna talk about the present, and specifically,

**[09:51](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=591s)** we're gonna talk about AI products. We're gonna talk about ways,

**[09:57](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=597s)** both good and bad, that products have been incorporating structure into their AI features.

**[10:07](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=607s)** It's really important to note the right struct-- Sorry, the right structure is very unique to your app, right? That's the whole point is that it gives your app a shape.

**[10:18](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=618s)** It helps your user understand what it's actually for.

**[10:22](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=622s)** So let's take something like Dot, right? Dot is a companion. Dot is sort of a journal, at least for me. And so the structure they added was that if you pinch out, you can see each day separated, right?

**[10:36](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=636s)** It feels a lot like a journal. And if you tap a person or two people, in this case my co-founders, I can see this, again, structured information about them and a timeline

**[10:48](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=648s)** every time I mention them to Dot. And so again, you're pulling that structure out of the chat.

**[10:55](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=655s)** Perplexity does a really good job of using structure to make their experience feel more like a search engine and less like ChatGPT, less like a chat you're having a conversation with, right?

**[11:05](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=665s)** And they do this by, you know, really pulling your title, you know, your query up top as like a title. You know, highlighting the sources it came from, and then having the answer below that, right?

**[11:18](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=678s)** And then having that take up the full page kind of regardless. So it makes it feel, again, like more like one shot, less something you're having a back and forth with.

**[11:29](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=689s)** Now I wanna talk about, uh, sort of an anti-pattern I've seen, which is, um, this is in the, the Vercel, uh, chatbot demo. I think Vercel does some of the coolest design work in the entire world.

**[11:41](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=701s)** I didn't like this one. Um, so this is like having this idea of almost ephemeral UI, but inside the flow of chat, right? And I get the appeal, right?

**[11:51](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=711s)** So actually, if we go back here... Sorry, this was the video I meant to show. Um, you know, you have a slider, right? So instead of having to, like...

**[11:57](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=717s)** You inquire about, you know, you wanna buy Doge, and it shows you this UI so you can adjust exactly how many instead of having to do it over text.

**[12:04](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=724s)** It's, it, you know, could be good. The problem is that when it's stuck inside this sort of unstructured thing, it starts, like, floating away as I try to ask follow-ups, right?

**[12:15](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=735s)** And then at some point, I even have two of them, right? So I go back up to the first one, I press purchase, and now I'm interacting with something that's completely di- different.

**[12:23](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=743s)** So it reminds me a lot of sort of that, the house in Up, right? It's just kind of up, up away.

**[12:29](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=749s)** So instead of trying to put structure, stuff it into this unstructured thing, I think the answer is you pull it out, right? You pull it off to the side.

**[12:39](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=759s)** And what that means is that as the conversation continues, you can just sort of update that structure

**[12:45](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=765s)** without disrupting where the user is. And that's exactly what Claude did with Artifacts, right? And I think why it's so successful is that they pulled out the structure, which is the app you're working on and iterating on, from the actual conversation.

**[13:00](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=780s)** And then so as you make changes, you can even go between the versions here without even having to scroll the conversation, right? So it's beautiful.

**[13:08](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=788s)** And it actually brings us to another thing that I think has been really effective for AI apps, which is this almost concept of version control.

**[13:16](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=796s)** So this was actually one of the, like, shipping, like, o- original ChatGPT features, which is kind of crazy. But if you edit a message, um, you can go between the versions, right?

**[13:26](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=806s)** And it actually maintains this entire tree. It's very complicated, um, but super powerful.

**[13:32](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=812s)** With v0, Vercel did something, again, amazing, where it feels extremely familiar, almost like you're working on Google Slides or something. Um, but you can go back and iterate, keep iterating on UI without having to be afraid that you, you're losing something, right?

**[13:48](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=828s)** So again, versions. Again, I think fa- familiarity is really one of the most important things for unbounded products. Um, I think Claude did an excellent job with this. Again, I'm, I'm hyping them up here.

**[14:01](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=841s)** But, uh, ChatGPT introduced memory across all of your chats, right? Completely unbounded. So when I tell it something about, you know, some sort of medical problem as I'm working on a JavaScript, it's like, you know, it, it knows that, which is very weird to me.

**[14:15](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=855s)** Um, I think this idea of projects and that structure of a project is very familiar. Um, so sharing context across a project makes more sense.

**[14:24](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=864s)** Agents are something that are extremely unfamiliar to most people,

**[14:29](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=869s)** and, uh, this idea of having, you know, all these different tasks, and you're feeding data between steps, whatever. But you know what is familiar

**[14:38](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=878s)** are spreadsheets, right? Spreadsheets are extremely familiar to, uh, not to me, actually, but to a lot of people. And, um,

**[14:46](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=886s)** I think the only real uses of agents I've seen in, in the world, in the real world, are, are spreadsheets. So this is Clay, right? And each column is essentially a step that an agent is taking, the user is defining.

**[14:59](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=899s)** So it's going across, it's building up kind of context across the spreadsheet. Each row, it's often almost you, you, you, you do it like a eval, right? So it's like you, you run the first ten rows, and then you run the next fifty thousand, a hundred thousand, right?

**[15:14](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=914s)** So you, you get it right. And you can see here, eventually you end up with the personalized email as the last column, um, but with all these steps in between.

**[15:24](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=924s)** The next thing that I think is extremely effective in helping people understand what your app is for and skipping all the sort of noise of prompt hacking, prompt engineering are examples and presets.

**[15:38](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=938s)** So ChatGPT, I think, was the first for this, where they had these, you know, message to comfort a friend, plan a relaxing day, and so on.

**[15:48](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=948s)** v0 does an awesome job with this, right? We're not, not just having those suggest-- those suggestions below, but they also have an explore page where you can see what other users are doing, what's actually working, right?

**[15:58](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=958s)** Again, try to, like, shortcut this, like, prompt, uh, you know, blank canvas problem.

**[16:06](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=966s)** Notion as well, right? They have a simple menu where you can change tone for text instead of having to, like, be like, uh, you know, "You are a very concise GPT," whatever, whatever, whatever, right?

**[16:16](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=976s)** So you're just using these tried and proven, uh, things that Notion can validate.

**[16:21](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=981s)** And that last point brings us to the future, right? So where are interfaces going in the future?

**[16:28](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=988s)** Uh, Linus gave an awesome talk last year, uh, where he described prompt engineering as this almost trying to drive a car, a llama trying to drive a car with a pool noodle from the back seat was, I think, his, his metaphor.

**[16:40](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1000s)** Uh, and there's some real truth to this, right?

**[16:43](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1003s)** And so I think, first of all, the future has a lot less prompt engineering. And we're already seeing this, right? We're already seeing this with, um, generative images, you know, the way that Apple designed it, where you're mixing and matching these different concepts.

**[16:59](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1019s)** Uh, you're able-- you know, there's a ton of demos on Twitter of people, you know, essentially you're going between emotions here in a more intuitive way.

**[17:07](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1027s)** And then just yesterday, Figma released this way of adjusting the tone of text, right, where you're going between professional, casual, expanded, concise.

**[17:16](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1036s)** The problem with this is that casual means a lot of different things, right? Casual for a Fortune 500 company and a, um, you know, direct-to-consumer cosmetics brand, uh, you know, with ads on, on TikTok, right?

**[17:30](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1050s)** These are very different things. Casual when talking to your best friend or a coworker, these are different. So how do we avoid being reductive when trying to offer these sorts of presets?

**[17:43](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1063s)** And the answer is you just, like, mil-- I, I don't know exactly how many zeros I put here, but you just, like, million X or billion X the number of presets, right?

**[17:50](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1070s)** So you have enough presets for everything. And

**[17:54](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1074s)** I think sparse autoencoders show a really promising path towards that. So if you guys have tried Golden Gate Claude, where you can kind of identify the one feature of Golden Gate bridgeness and amplify it, and it makes Claude obsessed with bridge-- uh, Golden Gate Bridges, uh, specifically, or the Golden Gate Bridge.

**[18:12](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1092s)** Uh, my friend Gidis has an amazing demo towards this, but for manipulating images, right? So you can see here he's increasing the amount of play of light and shadows, increasing the amount of serene forest streams or Venetian canals, um, in a, again, a very controllable and predictable way.

**[18:30](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1110s)** Okay, but, uh [laughs], so now we have a million, billion options, whatever. How do we avoid too many options?

**[18:37](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1117s)** I think this gets to point three, which is ranked presets. So these are presets that are personalized, searchable, and even invoked through natural language. They might not even be directly visible to the user.

**[18:49](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1129s)** So the user types in something like more friendly,

**[18:52](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1132s)** and you pull up the corresponding presets, like kindness, how close you are, how confrontational it is. Again, maybe they're directly editing it, maybe they're not.

**[19:03](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1143s)** And this gets to the last point, or second to last point, which is developer-defined personalization. So as soon as you're able to define those sort of features,

**[19:11](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1151s)** you can start tuning them per user. So each user,

**[19:16](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1156s)** in a way that you can't do with just text prompts today, right? Because text prompts are sort of this fragile house of cards where if you remove one word, the whole output changes.

**[19:26](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1166s)** So you're able to tune it per user.

**[19:30](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1170s)** And the last point, and especially true as you start, your, your app is gonna become increasingly different per user,

**[19:39](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1179s)** is shifting from evals to analytics. I don't think there's going to be some objectively correct, for a lot of domains, answer to things. Like, who was the first president?

**[19:49](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1189s)** Yes. But the right sort of tone for a summary for a specific user, I don't think so. And so I think that increasingly it's going to be about how do you understand if you're meeting the needs of your users and what they're asking for.

**[20:06](https://www.youtube.com/watch?v=5nOLb27hQ5w&t=1206s)** So, uh, that's it. Thank you so much. Oh yeah, we'll skip this one. And thank you so much for coming. [outro music]
