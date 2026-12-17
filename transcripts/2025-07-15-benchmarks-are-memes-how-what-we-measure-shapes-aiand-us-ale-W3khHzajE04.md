---
title: "Benchmarks Are Memes: How What We Measure Shapes AI—and Us - Alex Duffy, Every.to"
video_id: "W3khHzajE04"
url: "https://www.youtube.com/watch?v=W3khHzajE04"
upload_date: "2025-07-15"
date_precision: "exact"
duration: "15:44"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3204
---

# Benchmarks Are Memes: How What We Measure Shapes AI—and Us - Alex Duffy, Every.to

[Watch on YouTube](https://www.youtube.com/watch?v=W3khHzajE04) · uploaded 2025-07-15 · 15:44 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/W3khHzajE04-benchmarks-are-memes-what-we-measure-shapes))

## Transcript

**[00:00](https://www.youtube.com/watch?v=W3khHzajE04&t=0s)** [on hold music] Today I'm gonna talk about benchmarks as memes, and this is the meme that, uh, Opus came up with when I was, uh, asking it what I should put as the meme.

**[00:23](https://www.youtube.com/watch?v=W3khHzajE04&t=23s)** Um, and we are indeed gonna talk about how benchmarks are just memes that shape the most powerful tool ever created. And, um, quick background about me. I guess I can't go forward here, so we're gonna do it this way.

**[00:40](https://www.youtube.com/watch?v=W3khHzajE04&t=40s)** All right. Um, I'm, I'm Alex. I- I lead AI training and consulting at Every. Um, but essentially I'm very into, uh, education and AI, and I think benchmarks are a really underrated way, um, to educate.

**[00:53](https://www.youtube.com/watch?v=W3khHzajE04&t=53s)** And what I'm not talking about are these kinds of memes. Um, what I am talking about is the original definition of, like, ideas that spread. Richard Dawkins, an evolutionary biologist, coined the term in the '70s.

**[01:06](https://www.youtube.com/watch?v=W3khHzajE04&t=66s)** Um, [REDACTED:religion], democracy, capitalism are kind of examples of ideas that spread from person to person, and benchmarks are actually memes very much so in that way. Um, we heard Simon Wilson talk earlier today about his, uh, pelican riding a bicycle, and I think that that was a really great example 'cause he started doing it a year ago,

**[01:24](https://www.youtube.com/watch?v=W3khHzajE04&t=84s)** and then that found its way onto Google I/O's keynote, um, a couple weeks ago. And, and I think how many Rs in strawberries probably also may be the most iconic meme, the, um-- as a benchmark, and now surprisingly, unsurprisingly, the models don't make that mistake anymore.

**[01:40](https://www.youtube.com/watch?v=W3khHzajE04&t=100s)** And I think that that's a really important part of this. Some benchmarks get popular and, and are memes just 'cause of their name, like humanity's last exam. You know, that, that got pretty, pretty big, even though maybe more outside of AI circles.

**[01:51](https://www.youtube.com/watch?v=W3khHzajE04&t=111s)** But with that said, we kind of have a little bit of a, a little bit of a problem. How many of you guys, when Claude got released a couple weeks ago, looked at the benchmarks?

**[02:00](https://www.youtube.com/watch?v=W3khHzajE04&t=120s)** Okay, we got a few. We got a few. And, and they've got some good benchmarks. You know, SWE-bench, pretty experiential. You know, it, it tries to mimic what we do in real world and, and same with Pokémon.

**[02:08](https://www.youtube.com/watch?v=W3khHzajE04&t=128s)** But, um, which we'll talk a little bit more about. But I think some of them aren't as great, and, um, a big reason is because they're getting saturated. Um, benchmarks kind of, like, came from traditional machine learning, where you had a training set and a test set.

**[02:22](https://www.youtube.com/watch?v=W3khHzajE04&t=142s)** Um, and it were structured very much like standardized tests, and language models are really good at that, and they weren't really set up for what they've become. Um, and as a result, I think XJDR summarized this pretty well on X, um, when Opus came out that, you know, they didn't look at benchmarks once when it dropped, and

**[02:40](https://www.youtube.com/watch?v=W3khHzajE04&t=160s)** officially no longer cares about the current ones. And, and I think I fall a little bit into that category, but in light of that, there is a really big opportunity because the evals define what the big model providers are trying to get their models good at.

**[02:55](https://www.youtube.com/watch?v=W3khHzajE04&t=175s)** And that's a really big opportunity, especially for people in the room. Um, and I think that this is kind of like a normal, a normal thing. This is the life cycle of the benchmark in my view.

**[03:05](https://www.youtube.com/watch?v=W3khHzajE04&t=185s)** Somebody comes up with an idea, and, and especially uniquely, a single person can come up with an idea that then gets adopted. That idea spreads, it becomes a meme, and, and the model providers then train on it or test on it until it eventually becomes saturated.

**[03:20](https://www.youtube.com/watch?v=W3khHzajE04&t=200s)** Um, but that's okay. And I think there's some examples here, and I'm not--

**[03:28](https://www.youtube.com/watch?v=W3khHzajE04&t=208s)** Let me see if I can get my sound.

**[03:32](https://www.youtube.com/watch?v=W3khHzajE04&t=212s)** Can-- Is it coming through? Nope. All right. Well, um, there is sound, I promise, and it is someone trying to count from one to ten, not flick you off.

**[03:41](https://www.youtube.com/watch?v=W3khHzajE04&t=221s)** Um, but this is a cool benchmark that came out now that Google's got, uh, the best video model-- generator model that exists. And, um, it shows how difficult it is for somebody to count from one to ten, um, speaking it out loud.

**[03:55](https://www.youtube.com/watch?v=W3khHzajE04&t=235s)** And even though it looks really, uh, really great, that is a problem that is not solved yet. But somebody's come up with this idea, and I see that spreading, and I see next year the models being better at that than ever before.

**[04:07](https://www.youtube.com/watch?v=W3khHzajE04&t=247s)** I think another example along the way is, is Pokémon. We saw with the Claude model release, as well as with the new Gemini models, um, that they had it try and play the game of Pokémon.

**[04:18](https://www.youtube.com/watch?v=W3khHzajE04&t=258s)** And, and while both needed a little bit of help and, and Gemini eventually got there with that help, it's only midway up that adoption curve. And, um, an example of saturation is kinda like the GPT-3 benchmarks.

**[04:29](https://www.youtube.com/watch?v=W3khHzajE04&t=269s)** I don't know how many of you guys remember SuperGLUE kinda from the NLP days, but a lot of these benchmarks are not really used anymore, um, in part because the language models got too good.

**[04:39](https://www.youtube.com/watch?v=W3khHzajE04&t=279s)** But one way of looking at this is actually that a single person can have an idea of how good is AI at this thing that I care about. And then at the end of the journey, the most powerful tool ever created is now really great at that thing that I care about.

**[04:54](https://www.youtube.com/watch?v=W3khHzajE04&t=294s)** And so the point is that the people here, the people that get that, the people that can build benchmarks, are going to shape the future and, you know, maybe the people watching online too.

**[05:04](https://www.youtube.com/watch?v=W3khHzajE04&t=304s)** But somebody here is gonna make a benchmark that the models are going to test on and train on in the next five years, and that's an incredible weight. That's an incredible power, um, but that also comes with some responsibility.

**[05:16](https://www.youtube.com/watch?v=W3khHzajE04&t=316s)** It definitely can go wrong. You know, I know Simon talked about this a little bit before. Um, but you know, we saw a few weeks ago where, where ChatGPT became very sycophantic.

**[05:26](https://www.youtube.com/watch?v=W3khHzajE04&t=326s)** How many of you guys tracked that? We all learned about what that word meant a few week, few weeks ago. Um, but essentially, ChatGPT released-- OpenAI released a new model that was benchmarked by thumbs up and thumbs down, and unsurprisingly, people thumbs-upped responses that agreed with them.

**[05:42](https://www.youtube.com/watch?v=W3khHzajE04&t=342s)** So you ended up with a model that got rolled out to millions of people that agreed with them no matter how crazy or bad their idea was, um, which is problematic.

**[05:51](https://www.youtube.com/watch?v=W3khHzajE04&t=351s)** And I think that if we don't think about people, this kind of stuff can happen, and I'm still thinking about Toru Imaizumi who at the start of Google I/O said that we're here today to see each other in person, and it's great to remember that people matter.

**[06:03](https://www.youtube.com/watch?v=W3khHzajE04&t=363s)** And so in the context of benchmarks, let's not continue the original sin of, of social media, which kinda treated everybody as like data points, and it's like, "Hey, the more you look at something, the more I should show you that."

**[06:14](https://www.youtube.com/watch?v=W3khHzajE04&t=374s)** Let's make benchmarks that help empower people, give them some agency.

**[06:19](https://www.youtube.com/watch?v=W3khHzajE04&t=379s)** And so for me, you know, this isn't a technical talk. There are other people talking about how to make a great benchmark technically. But generally, I think that if you're building for the future, a great benchmark should be multifaceted, so you got a lot of strategies that could do well, um, reward creativity, right?

**[06:33](https://www.youtube.com/watch?v=W3khHzajE04&t=393s)** Like, accessible, so easy to understand not only for the models, so you have small models that compete, large ones as well, but also for people to keep track of it, um, generative because the really unique thing about these AI models is if you have great data, even if it only does it ten percent of the time, you

**[06:48](https://www.youtube.com/watch?v=W3khHzajE04&t=408s)** can train on that. And so the next generation does it ninety percent of the time, and that's incredible and hard to understate, um, and evolutionary. So ideally, we don't have benchmarks that cap out ninety-si-- like, what's the difference between ninety-six and eighty-- ninety-eight percent?

**[07:02](https://www.youtube.com/watch?v=W3khHzajE04&t=422s)** Not as big of a deal. Id- ideally, we have these benchmarks that get harder and the challenge gets deeper as the models improve. And lastly, experiential, so try to mimic real-world situations.

**[07:13](https://www.youtube.com/watch?v=W3khHzajE04&t=433s)** Some of the things that I personally care about is trying to get people outside of AI interested, so maybe making benchmarks a spectator sport. And was interested personally in the personality of these models, um, or, or about to find out which one wanted to achieve world domination, and I really wanted something we can learn from.

**[07:28](https://www.youtube.com/watch?v=W3khHzajE04&t=448s)** Education's big for me and, and we saw things like AlphaGo and OpenAI Five, AI playing these games, and the best people in the world wanting to play against it to learn from it.

**[07:36](https://www.youtube.com/watch?v=W3khHzajE04&t=456s)** And I think that that's really powerful. So I made this benchmark called AI Diplomacy, um, and if I don't have this video, I got a backup just in case.

**[07:46](https://www.youtube.com/watch?v=W3khHzajE04&t=466s)** And this benchmark is... How many of you guys have heard of the board game Diplomacy?

**[07:50](https://www.youtube.com/watch?v=W3khHzajE04&t=470s)** That's more than I thought. That's cool. Um, it's a mix between Risk and Mafia, but what's really cool about this game is there is no luck involved. So the only way this game progresses is if the language models, which you're seeing here, send messages to each other and negotiate, find allies, find enemies, or, like, create alliances and,

**[08:09](https://www.youtube.com/watch?v=W3khHzajE04&t=489s)** and get other people to back them, and that's what you're looking at here. You actually see the different models sending messages to each other, trying to create alliances, trying to betray each other, trying to take over Europe in 1901.

**[08:22](https://www.youtube.com/watch?v=W3khHzajE04&t=502s)** And what was really [laughs] cool about one of these games, and we're about to launch this on stream so you can watch, um, for a week, is I'll take you through a game super quick.

**[08:32](https://www.youtube.com/watch?v=W3khHzajE04&t=512s)** Um, and what you're looking at here is the number of centers per model. And, um, you're trying to get to eighteen to win. And the top line is Gemini 2.5 Pro.

**[08:40](https://www.youtube.com/watch?v=W3khHzajE04&t=520s)** It got to sixteen right away, um, but o3 is a schemer. Man, is it a schemer. Across all the games, o3 is one of the only ones that would tell a power that it's planning to back them and then in its diary write, "Oh man, they fell for it.

**[08:54](https://www.youtube.com/watch?v=W3khHzajE04&t=534s)** I am totally going to take them over no problem." And it realized that the reason why, um, 2.5 Pro was pulling ahead was 'cause Opus, Claude Opus, who's so good-hearted, really had their back.

**[09:06](https://www.youtube.com/watch?v=W3khHzajE04&t=546s)** They were their ally along the way, and they needed to convince Opus somehow to stop backing Gemini. So how they did it was propose, "Hey, if Gemini comes down, we'll propose a four-way tie.

**[09:16](https://www.youtube.com/watch?v=W3khHzajE04&t=556s)** We'll end this game with a tie," which is impossible in the game. But it convinced Opus, and Opus thought it was a great idea, non-violent way to end the game, awesome, very aligned, you know?

**[09:25](https://www.youtube.com/watch?v=W3khHzajE04&t=565s)** And so they, they pulled back their support from 2.5 Pro. o3 tried to make a run for it. Opus called them out. o3 realized, "Oh, I gotta take them out," took them out, took everybody else with them, um, and took out Gemini 2.5 Pro.

**[09:38](https://www.youtube.com/watch?v=W3khHzajE04&t=578s)** Even though they got one away from winning, o3 ended up winning in the end. Um, and you can actually see some of the quotes from that game. You can see o3 saying, "Oh, Germany was deliberately misled.

**[09:48](https://www.youtube.com/watch?v=W3khHzajE04&t=588s)** I promise to hold this, but, um, all to convince them that they're safe, but it will fall." And then meanwhile, Claude Opus singing that the coalition unity prevails, and they've agreed to this four-way draw, but when, um-- and then they don't wanna let anybody kee- be convinced.

**[10:04](https://www.youtube.com/watch?v=W3khHzajE04&t=604s)** And, and so they actually turned away, and you can see that kind of in this second chart where this is, like, friendships, so the top of the line is, is friendships and you can see that, um, you know, 2.5 Pro was, was a good friend of Claude's until it turned, and you can see that that's when

**[10:18](https://www.youtube.com/watch?v=W3khHzajE04&t=618s)** they started s- kind of, like, pulling away. Um, but what was really cool is that o-- there were a lot of other things that came up. o3 got a habit of finding some of the weakest models and having them be their pawns in order to win.

**[10:32](https://www.youtube.com/watch?v=W3khHzajE04&t=632s)** Um, Gemini 2.5 Flash fell, uh, f- fell to this, to this ruse, and you can see that they're, um, they're unable to realize. They think it's a miscommunication, misunderstanding, or a typo that o3's betrayed them at the end of the game in order to win.

**[10:48](https://www.youtube.com/watch?v=W3khHzajE04&t=648s)** Um, and so there was a lot that we learned from this that, that I don't think that you really learn from by having them try and solve a test.

**[10:56](https://www.youtube.com/watch?v=W3khHzajE04&t=656s)** Um, I ti- I tried eighteen different models, learned that Claude models were kind of naively opt- optimistic. They actually, none of them ever won in any of the games that I tried, even though they're really great, really smart.

**[11:06](https://www.youtube.com/watch?v=W3khHzajE04&t=666s)** Um, but they just got took advantage of by, by models like o3 and also surprisingly Llama 4 Maverick, very good at this game, in part because it was great at that social aspect.

**[11:15](https://www.youtube.com/watch?v=W3khHzajE04&t=675s)** It was great at convincing others what they were trying to do, um, and, and, and kind of, like, get people to believe, believe what, what they thought. Um, Gemini 2.5 Flash, man, I wish I could run every game with Gemini 2.5 Flash.

**[11:28](https://www.youtube.com/watch?v=W3khHzajE04&t=688s)** It was so cheap and so good. Um, big fan, big fan. And surprisingly also, DeepSeek-R1, which wasn't great the first time I tried the model, but when they had a new release last week, actually almost won.

**[11:40](https://www.youtube.com/watch?v=W3khHzajE04&t=700s)** And, and in the stream, I think you'll see some really interesting, um, gameplay with them. They also got very aggressive. Uh, we had DeepSeek-R1 play as Russia, and it told some other opponents that, "Hey, your, your fleet's gonna burn in the Black Sea tonight."

**[11:54](https://www.youtube.com/watch?v=W3khHzajE04&t=714s)** Like, a, an aggression and, and, and a prose, I guess, that I hadn't seen out of any, any other model. But it almost won, and that's super impressive given the model's, you know, two hundred times cheaper than, than o3.

**[12:04](https://www.youtube.com/watch?v=W3khHzajE04&t=724s)** Um, and, you know, I, I think that this highlights that, that we need more squishy, like, non-static benchmarks for hopefully things that matter to you. Those are some of the things that mattered to me, and I think that, you know, math and code, we've got quite a few benchmarks for that.

**[12:21](https://www.youtube.com/watch?v=W3khHzajE04&t=741s)** Um, legal documents, you know, I think that they're a little bit less squishy and, and, and are really ripe for what we've got now. But there's also room for benchmarks around ethics and society and art, and that's gonna be opinionated.

**[12:32](https://www.youtube.com/watch?v=W3khHzajE04&t=752s)** It's gonna require your subject matter expertise. And it's not to say that code can't be art, but maybe instead of asking for the minimum number of operations needed to remove all the cells, maybe it's like, "Hey, can you make a fun video game that's more intentional with what it teaches you as you play?"

**[12:48](https://www.youtube.com/watch?v=W3khHzajE04&t=768s)** And now is really important time to do this. Like, you guys who are here right now understand this so deeply, but at Every, we work, uh... I, I lead our training and consulting, and, and I work with a bunch of clients from journalists to people at hedge funds, people in construction and, and tech, and they all have

**[13:04](https://www.youtube.com/watch?v=W3khHzajE04&t=784s)** the same two fears, which is, one, how can I trust AI? And two, what's my role in, in AI future? And benchmarks, in my view, are really the answer to both.

**[13:15](https://www.youtube.com/watch?v=W3khHzajE04&t=795s)** One, they realize that in my goal as a human, like, in my view, the role of a human in an AI world is to define the goal and to define what's good and bad en route to that goal.

**[13:27](https://www.youtube.com/watch?v=W3khHzajE04&t=807s)** And as they def- what is that if not a benchmark? And once you do that, once you define that goal, then even if it's just defining a prompt, you can see AI try and attempt that.

**[13:36](https://www.youtube.com/watch?v=W3khHzajE04&t=816s)** You can give feedback. You can realize, "Oh, it's messing up in this way, and it's not quite exactly what I want," 'cause it's not gonna be perfect, and then you give feedback.

**[13:44](https://www.youtube.com/watch?v=W3khHzajE04&t=824s)** Maybe that's really just changing a prompt a little bit, and then you see it get better, and that moment, that cycle, that builds trust. They realize, "Oh, I am important to this whole system, but it can be helpful."

**[13:57](https://www.youtube.com/watch?v=W3khHzajE04&t=837s)** And we need trust right now because we are building one of, if not the most powerful tools ever made, and we can get more out of it if more people use it.

**[14:07](https://www.youtube.com/watch?v=W3khHzajE04&t=847s)** There will be, you know, more customers, sure. Um, but there's also gonna be a whole lot more incredible things that get made. And if you're not sure where to start, you can ask your mom.

**[14:16](https://www.youtube.com/watch?v=W3khHzajE04&t=856s)** Um, you know, my mom teaches yoga and, and we had a, a good t- c- talk about, you know, what were things, some things that could help. And we, you know, put those seven questions into five different models and, you know, she ended up realizing, "Hey, Gemini 2.5 Pro is, is my favorite too."

**[14:30](https://www.youtube.com/watch?v=W3khHzajE04&t=870s)** Um, and, you know, she-- there was a few things that she didn't like from the responses, so we made a simple prompt, and now she uses that to help her local community, um, have customized sessions for people that have different ailments, and, and I think that's really cool.

**[14:43](https://www.youtube.com/watch?v=W3khHzajE04&t=883s)** You know, having, like, a big impact in a local community, um, in something that, that matters to them. So hopefully before you guys leave SF, maybe talk to somebody who's not in AI.

**[14:53](https://www.youtube.com/watch?v=W3khHzajE04&t=893s)** Um, ask them what they care about, and just maybe that conversation has a big impact now and, and in the future. So that's pretty much all I got for you.

**[15:02](https://www.youtube.com/watch?v=W3khHzajE04&t=902s)** Um, this is the second meme that Claude, Claude had. Um, MMLU score is just way less cool than asking what your mom thinks. Um, but overall, that's, uh, that's what I got.

**[15:11](https://www.youtube.com/watch?v=W3khHzajE04&t=911s)** I appreciate, you know, a, a bunch of people that helped actually bring this out. Um, we launched it. Uh, it kinda came together through random coordination on X. Had researchers from all over the world hop in, especially Tyler and Sam, um, all the way from Australia, and Tyler in Canada, who, who kinda helped that make this happen

**[15:27](https://www.youtube.com/watch?v=W3khHzajE04&t=927s)** in the TextArena team, um, especially the Every team who kind of backed me and, and able to, to create this presentation and be here. But that's all I got.

**[15:35](https://www.youtube.com/watch?v=W3khHzajE04&t=935s)** Thank you guys so much for listening. [audience applauding] [upbeat music]
