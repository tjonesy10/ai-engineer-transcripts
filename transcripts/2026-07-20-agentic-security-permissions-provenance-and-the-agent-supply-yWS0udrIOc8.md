---
title: "Agentic Security: Permissions, Provenance, and the Agent Supply Chain — Steve Yegge, Gas Town"
video_id: "yWS0udrIOc8"
url: "https://www.youtube.com/watch?v=yWS0udrIOc8"
upload_date: "2026-07-20"
date_precision: "exact"
duration: "22:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3780
---

# Agentic Security: Permissions, Provenance, and the Agent Supply Chain — Steve Yegge, Gas Town

[Watch on YouTube](https://www.youtube.com/watch?v=yWS0udrIOc8) · uploaded 2026-07-20 · 22:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/yWS0udrIOc8-agentic-security-permissions-provenance-agent))

## Transcript

**[00:00](https://www.youtube.com/watch?v=yWS0udrIOc8&t=0s)** [upbeat music] All right. Hey, everybody. Uh, yeah, yeah, yeah, yeah.

**[00:17](https://www.youtube.com/watch?v=yWS0udrIOc8&t=17s)** Okay. I have about 18 minutes. Um, I have a slide deck here that, that Claude put together for me, but Claude still can't do very good slide decks, so I apologize for that.

**[00:28](https://www.youtube.com/watch?v=yWS0udrIOc8&t=28s)** Just, just, just focus on me, right, right here.

**[00:33](https://www.youtube.com/watch?v=yWS0udrIOc8&t=33s)** This is like the most fun thing to do ever now. If I, if I start, like, running out of time, can, can you, like, call time for me? All right.

**[00:41](https://www.youtube.com/watch?v=yWS0udrIOc8&t=41s)** Perfect. So I'm Steve Yegge. I am here on behalf of Snyk today. I am not getting paid for this talk or anything like that. They were really nice enough to buy me a ticket to the conference, which is cool, but I'm mostly here because I wanted to hang out with all of you, and I don't bite, and

**[00:58](https://www.youtube.com/watch?v=yWS0udrIOc8&t=58s)** feel free to come and say hi afterwards. I, I wander the halls, amazed at all the brand logos. Um, I'm up here because [laughs]

**[01:08](https://www.youtube.com/watch?v=yWS0udrIOc8&t=68s)** like, the title of my talk is, like, Agentic Security, but the real title of my talk is Be Scared. [laughs]

**[01:18](https://www.youtube.com/watch?v=yWS0udrIOc8&t=78s)** Hey, I... Come on. Come on. Le- level with me. Who here is scared?

**[01:25](https://www.youtube.com/watch?v=yWS0udrIOc8&t=85s)** That's good, but you're all in the security talks. Of course you are. The problem is they aren't out there. [laughs]

**[01:31](https://www.youtube.com/watch?v=yWS0udrIOc8&t=91s)** Right? I s- I went to Commonwealth, uh, ugh, I went to so many places last year, but I w- one of these big banks I was at, I was talking to their chief security architect in December, and I was doing a Q&A and talking about vibe coding, and everyone was, like, asking me questions, and I was, you

**[01:47](https://www.youtube.com/watch?v=yWS0udrIOc8&t=107s)** know, knocking them out of the park, and he stands up real quiet at the end, and he goes, "Yeah, so..." [laughs]

**[01:54](https://www.youtube.com/watch?v=yWS0udrIOc8&t=114s)** He goes, "If everyone's shipping code at the same, sorry, at 10 times faster, and the defect rate stays the same, the security defect, right, the, the, the vulnerability rate,

**[02:10](https://www.youtube.com/watch?v=yWS0udrIOc8&t=130s)** then that, doesn't that mean that the defect surface goes up by 10X?"

**[02:16](https://www.youtube.com/watch?v=yWS0udrIOc8&t=136s)** And I [laughs] it hit me so hard, I, I sank down to my knees. I was just like, "What are we gonna do about this?" Because it's a really, really important point, 'cause the subtle implied question is not if the defect rate [laughs] stays the same.

**[02:31](https://www.youtube.com/watch?v=yWS0udrIOc8&t=151s)** The defect rate's gonna get worse, a lot worse, with AIs writing the code.

**[02:39](https://www.youtube.com/watch?v=yWS0udrIOc8&t=159s)** And so [laughs] y- I didn't have an answer for him. I actually have a partial answer for you today, and I'll share it with you, but it's only a partial answer.

**[02:49](https://www.youtube.com/watch?v=yWS0udrIOc8&t=169s)** The real answer is you have to be scared of what's coming. All right?

**[02:55](https://www.youtube.com/watch?v=yWS0udrIOc8&t=175s)** And it's bec- [laughs] it's bec- it's, it's, it's... Do I have a slide about this? Yeah. So it's not just that you're just, like, putting in more of the same defects, cross-site scripting and blah, blah, blah.

**[03:08](https://www.youtube.com/watch?v=yWS0udrIOc8&t=188s)** You're still putting those in. Fable wrote a cr- an XSS vulnerability during the short time that I had with it. Not its fault. We'll talk about it in a minute.

**[03:19](https://www.youtube.com/watch?v=yWS0udrIOc8&t=199s)** But those are the old ones. They, right, we all, we all know how to fix those. There's new vulnerability types and new attack surfaces coming, and they're here, and many of them are incredibly well-polished.

**[03:32](https://www.youtube.com/watch?v=yWS0udrIOc8&t=212s)** Like, what's an example? You guys know about slop squatting?

**[03:36](https://www.youtube.com/watch?v=yWS0udrIOc8&t=216s)** Right? Where the AI hallucinates, uh, a, a package name. Let's say that you want a graph database, and so you're like, "Okay, I'm gonna use this graph database," and the AI goes, "Oh, yeah, I know.

**[03:45](https://www.youtube.com/watch?v=yWS0udrIOc8&t=225s)** It's, you know, it's Graphy123," and it goes off to the package manager and downloads Graphy123, and it builds, and it runs, and the tests pass, and it looks right, but what it downloaded was a backdoor.

**[04:00](https://www.youtube.com/watch?v=yWS0udrIOc8&t=240s)** Because that Graphy123 wasn't a real package, but somebody noticed that the LLMs are hallucinating its name, and they uploaded one that does exactly the same thing as the one it thought it was getting, plus a vulnerability.

**[04:11](https://www.youtube.com/watch?v=yWS0udrIOc8&t=251s)** Bonus. Yeah? Is that scary? Yeah, it should be. It should be. How do you even detect that that's happening?

**[04:22](https://www.youtube.com/watch?v=yWS0udrIOc8&t=262s)** So, so [laughs] we're entering a world where everything you write, every bit of code that you generate, is gonna have to get far more security scrutiny than it's ever had before,

**[04:41](https://www.youtube.com/watch?v=yWS0udrIOc8&t=281s)** okay? It's just, it, you're not... It's hard for me to convey how scared I am, all right?

**[04:49](https://www.youtube.com/watch?v=yWS0udrIOc8&t=289s)** But let's start with where it gets generated. Now, when I worked at Google, I worked really close with the TAP team. They did tests, the Test Automation Platform, yeah?

**[04:58](https://www.youtube.com/watch?v=yWS0udrIOc8&t=298s)** And they, uh, so they ran all of the unit tests and integration tests at Google. They had a massive fleet, you know, and, and they learned stuff about how bugs work, and how bugs work is they have a li- they have, like, a life cycle where w- if you see the bug right away, you'll fix it, and

**[05:15](https://www.youtube.com/watch?v=yWS0udrIOc8&t=315s)** the longer the time goes for when you see a warning or some sort of issue, the longer that passes, okay, it's got this sort of half-life of urgency, and all of a sudden, eh, it ain't really biting anyone anymore, okay?

**[05:28](https://www.youtube.com/watch?v=yWS0udrIOc8&t=328s)** This is how we handle all of our bugs. At, at Google, they recognize that this is such a human nature phenomenon that they worked really hard to, to move the reporting of bugs as you were typing

**[05:43](https://www.youtube.com/watch?v=yWS0udrIOc8&t=343s)** because that's when you're most likely to fix it. If you make a bug and it goes, "By the way, there's a divide by zero here," or there's a backdoor or vulnerability or whatever, you'll, you'll fix it right there.

**[05:53](https://www.youtube.com/watch?v=yWS0udrIOc8&t=353s)** But if it gets to code review time, you're like, "Is it really worth it?" Right? And the problem, folks, is that that works for all classes of bugs except for security.

**[06:06](https://www.youtube.com/watch?v=yWS0udrIOc8&t=366s)** There's no half-life on it biting you. It's not like, oh, because users aren't getting bothered by this security vulnerability that it's not a problem over time. The problem compounds over time.

**[06:18](https://www.youtube.com/watch?v=yWS0udrIOc8&t=378s)** Yeah? So you have to treat this class of vulnerabilities the way that Google treated their top vulnerabilities at the time, which is to surface them at the developer's fingertips.

**[06:31](https://www.youtube.com/watch?v=yWS0udrIOc8&t=391s)** What if the developer doesn't have any fingers? I don't know, how, how many fingers do LLMs have? Um,

**[06:41](https://www.youtube.com/watch?v=yWS0udrIOc8&t=401s)** then you need to surface it to the LLMs. But wait, you say, wait, wait, wait, wait, wait, wait. Fable's really smart, or at least it seemed that way for the two days I got to use it.

**[06:52](https://www.youtube.com/watch?v=yWS0udrIOc8&t=412s)** Uh, can't Fable just write secure code, right? I mean, come on. Come on. You, you all know sec- I mean, you're all here in this room, right? You all know security is an arms race, one that never ends, one that's going up exponentially with Moore's Law, one that's gonna get real uncomfortable when quantum comes along.

**[07:09](https://www.youtube.com/watch?v=yWS0udrIOc8&t=429s)** Thank goodness that's like five to seven years away.

**[07:13](https://www.youtube.com/watch?v=yWS0udrIOc8&t=433s)** Uh, my buddy says 15, so maybe somewhere in between. But in the meantime, right, LLMs are a real problem. Yeah.

**[07:22](https://www.youtube.com/watch?v=yWS0udrIOc8&t=442s)** So how do you surface, how do you surface the vulnerabilities? Well, first I wanted to figure out how to do it myself. I have a game I've been working on for 30 years.

**[07:30](https://www.youtube.com/watch?v=yWS0udrIOc8&t=450s)** I just had Fable do a security hardening pass during the time I had it. Went through and it did all my cloud hardening, and it found a bunch of credentials, and did a, a bunch of stuff.

**[07:42](https://www.youtube.com/watch?v=yWS0udrIOc8&t=462s)** And it started giving me these vibes like, yep, yep, hardening pass, looking pretty good. So I ran Snyk, right? And I, I don't have the numbers here. Uh, yeah, I didn't, I didn't include the numbers 'cause, uh, I'm dumb.

**[07:54](https://www.youtube.com/watch?v=yWS0udrIOc8&t=474s)** But, um, uh, it found 241 vulnerabilities, right? Just a ton that Fable hadn't even thought to look for, right? Uh, and it's because, look...

**[08:07](https://www.youtube.com/watch?v=yWS0udrIOc8&t=487s)** So I, I th- I've told people about the rule of five. When you do things with LLMs, often you have to get them to do up to four to five reviews of the work that they did before it's like actually ready to ship.

**[08:17](https://www.youtube.com/watch?v=yWS0udrIOc8&t=497s)** And it's because their cognitive process is very similar to ours, and it goes through a draft, and then a revision, and then polish and editing until it's, you know, it's finally ready to go.

**[08:29](https://www.youtube.com/watch?v=yWS0udrIOc8&t=509s)** It's like painting a wall. Some things you don't just do all in one pass. You do them in multiple passes, right?

**[08:36](https://www.youtube.com/watch?v=yWS0udrIOc8&t=516s)** So, um, security is one of the... So w- what I found, I wrote a book on vibe coding last year. I d- did more vibe coding, I think, than anyone, you know, two, two years ago.

**[08:53](https://www.youtube.com/watch?v=yWS0udrIOc8&t=533s)** And, and what I found was, um, that they're really good at doing one thing at a time.

**[09:02](https://www.youtube.com/watch?v=yWS0udrIOc8&t=542s)** Even the really good models like Fable, right, just because of this multi-pass painting a wall phenomenon. You gotta give them one task at a time, which means you can't give them security at the same time as you give them correctness.

**[09:16](https://www.youtube.com/watch?v=yWS0udrIOc8&t=556s)** They'll do a half-ass job of both, and you don't want a half-ass job of either of those, it turns out. [laughs] So you do it in two passes, right? Now, uh, five, it's been five months now, but five months ago, I wrote an essay called Software Survival 3.0, where I talked about what software has to do to survive

**[09:33](https://www.youtube.com/watch?v=yWS0udrIOc8&t=573s)** when LLMs can synthesize it all. I don't know if any of you all saw that, but the basic, the basic gist of it is that LLMs can synthesize any software that they want, but they're very lazy in a good way, right?

**[09:46](https://www.youtube.com/watch?v=yWS0udrIOc8&t=586s)** Lazy in like they don't wanna spend tokens if they don't have to, because that's money and power and bad for the planet and bad for your wallet and so on, right?

**[09:54](https://www.youtube.com/watch?v=yWS0udrIOc8&t=594s)** And so they use tools to help them whenever it can save tokens, right?

**[10:01](https://www.youtube.com/watch?v=yWS0udrIOc8&t=601s)** So tying it all together, if the LLMs are doing the coding and they're happy to use tools to help them offload cognition, you see where this is going? Give them Snyk, give them Chainguard, and I still think there's a missing piece in this picture that I'll tell you about at the end.

**[10:19](https://www.youtube.com/watch?v=yWS0udrIOc8&t=619s)** Um, Chai- I don't know if you all know about Chainguard. Chainguard, uh,

**[10:25](https://www.youtube.com/watch?v=yWS0udrIOc8&t=625s)** Chainguard is a supply chain that you sign up for, and they give you images that have been pre-vetted to not have vulnerabilities, and they update them. So it's your inputs, okay?

**[10:36](https://www.youtube.com/watch?v=yWS0udrIOc8&t=636s)** And then Snyk handles everything else. The code that you write, the code that the LLM writes, the dependencies that you're pulling in from slop squatting, right, the innocent stuff. It can find...

**[10:49](https://www.youtube.com/watch?v=yWS0udrIOc8&t=649s)** My understanding is that Snyk can actually find vulnerabilities that are proprietary, that only they know about because they're ahead of the CVE registry. I've, I... Is there some truth to that?

**[10:59](https://www.youtube.com/watch?v=yWS0udrIOc8&t=659s)** When I ran them on my code base, it didn't find any vulnerabilities that weren't already public CVEs, but damn, it was easy to use, right?

**[11:09](https://www.youtube.com/watch?v=yWS0udrIOc8&t=669s)** I think that s- a tool like Snyk is gonna give your LLMs superpowers, okay? 'Cause what you do is you add it as a pass to the prompt that you give them for whatever they're doing, and say, "One last thing to look at," and have them run your security analysis, all of the tools, get the open source

**[11:31](https://www.youtube.com/watch?v=yWS0udrIOc8&t=691s)** ones, get the Snyk one, get the Chainguard one, get the, all of them, and have them

**[11:37](https://www.youtube.com/watch?v=yWS0udrIOc8&t=697s)** check each other's work too, right, if you wanna get really serious about this on launch time, right? But secure your supply chain, because Five Eyes is warning us, yeah.

**[11:47](https://www.youtube.com/watch?v=yWS0udrIOc8&t=707s)** My poor, my poor game. By the way, please, please, I just told you that my game has 241 vulnerabilities. Don't go hack my game. Give me a couple days to fix the bugs, yeah?

**[11:56](https://www.youtube.com/watch?v=yWS0udrIOc8&t=716s)** We all good here? Good. All right. But if you do hack it, you're gonna bother like five players, all right? [audience laughing] Okay. They're very loyal. Um, look, Five Eyes- Which is like a bunch of, right, governing...

**[12:10](https://www.youtube.com/watch?v=yWS0udrIOc8&t=730s)** It's, it's big countries that are, have, have their eye on, on the cybersecurity, you know, landscape. They just announced that it is now months, not years, until it starts happening.

**[12:18](https://www.youtube.com/watch?v=yWS0udrIOc8&t=738s)** It. You all know what it is, right? It is when

**[12:26](https://www.youtube.com/watch?v=yWS0udrIOc8&t=746s)** open source models catch up to Mythos. Does anybody here believe open source models are gonna catch up to Mythos?

**[12:35](https://www.youtube.com/watch?v=yWS0udrIOc8&t=755s)** Interesting that it's about 50/50. Anyone got a timeframe in mind?

**[12:40](https://www.youtube.com/watch?v=yWS0udrIOc8&t=760s)** Two months. Six months. December.

**[12:43](https://www.youtube.com/watch?v=yWS0udrIOc8&t=763s)** Who said December? That's pretty accurate.

**[12:45](https://www.youtube.com/watch?v=yWS0udrIOc8&t=765s)** Uh, there was a talk yesterday. He showed the line.

**[12:47](https://www.youtube.com/watch?v=yWS0udrIOc8&t=767s)** Cheater. [laughs] Yeah, it's about seven months, so... Actually, it's shrinking, so it's probably about six months now. Yeah. And Mythos is real, real good at hacking your systems. [sighs]

**[12:59](https://www.youtube.com/watch?v=yWS0udrIOc8&t=779s)** And, and just, just remember you can't trust it to automatically write good code any more than you can trust it to write elegant code by default. That's a separate concern.

**[13:12](https://www.youtube.com/watch?v=yWS0udrIOc8&t=792s)** It's a separate pass. You can't expect it to write performant code by default. That's another pass. You see what I'm saying? You can't expect it to necessarily write the code according to your company coding standards, okay?

**[13:24](https://www.youtube.com/watch?v=yWS0udrIOc8&t=804s)** These are all passes that go through your code, and I just want you to remember that security should be your first one and your last one, okay? Give it extra.

**[13:34](https://www.youtube.com/watch?v=yWS0udrIOc8&t=814s)** Okay, and the last thing I wanted to talk to you about, first of all, go do all this, and second of all, uh, the last thing is really tru- tru- truthfully, okay?

**[13:44](https://www.youtube.com/watch?v=yWS0udrIOc8&t=824s)** Dial it in here, folks. Go to your families offline, like, in person, and get your, your code words refreshed. 'Cause another kind of scam that's coming along is you get a call from a family member who's in distress, and they need money, and it's very convincing, and there's a video of them, and you're gonna need a way

**[14:04](https://www.youtube.com/watch?v=yWS0udrIOc8&t=844s)** to distinguish them from, from AI. Okay? It's months away, and some of your families are gonna be slow to catch on to this stuff, but bank accounts will be drained.

**[14:15](https://www.youtube.com/watch?v=yWS0udrIOc8&t=855s)** I heard that Congress was given secret demos of draining bank accounts. I've been scared of this for close to two years. I heard one talk from a security researcher almost two years ago at ETLS Las Vegas, and he stood up in front of the crowd and he said, "You're all not scared enough of what's coming.

**[14:34](https://www.youtube.com/watch?v=yWS0udrIOc8&t=874s)** It'll affect you personally, not just your company." Okay? So that's my message to you. It's not a message of hope and positivity today. [laughs]

**[14:43](https://www.youtube.com/watch?v=yWS0udrIOc8&t=883s)** But it is a, it is a message that, that's, that should be clear, crystal clear, is that there are tools, open source tools, free tools, commercial tools, okay? Techniques, practices, okay?

**[14:56](https://www.youtube.com/watch?v=yWS0udrIOc8&t=896s)** That you can use right now to get started on fighting in this arms race and protecting yourself, and that's all I've got today. Thank you. [audience applauding]

**[15:12](https://www.youtube.com/watch?v=yWS0udrIOc8&t=912s)** We do have time for a couple questions.

**[15:13](https://www.youtube.com/watch?v=yWS0udrIOc8&t=913s)** Questions? We ready to go?

**[15:30](https://www.youtube.com/watch?v=yWS0udrIOc8&t=930s)** Sweet. Um, just super simple. What has surprised you recently in the world of AI coding?

**[15:37](https://www.youtube.com/watch?v=yWS0udrIOc8&t=937s)** What has surprised me in the world of AI coding? Well, I'm not really super representative. I spend a lot of my time trying to predict the future by, like, hammering agents really, really hard.

**[15:49](https://www.youtube.com/watch?v=yWS0udrIOc8&t=949s)** Yeah. Um, so, um, uh, you know, one of the surprises, and I shouldn't have been surprised, but one of the surprises is that AI is moving faster than the world is moving.

**[16:02](https://www.youtube.com/watch?v=yWS0udrIOc8&t=962s)** Uh, tech is moving ses- faster than society can move, and the surprises show up when friends, smart friends, resist, uh, you know, the inevitability of AI and they call it psychosis or they, right, or they poo-poo it and they say, "Well, it'll never be actually smart," or whatever.

**[16:23](https://www.youtube.com/watch?v=yWS0udrIOc8&t=983s)** They, they can't see the curve, right? And, uh, and that surprises me. Uh, maybe it shouldn't. Um, it sh- shows a sort of tunnel vision. I think people have a tendency to look about three months back and about three months forward and be like, "Oh, it looks pretty flat."

**[16:39](https://www.youtube.com/watch?v=yWS0udrIOc8&t=999s)** Right? But, but... And so that, that surprises me, that people aren't, honestly, that people aren't more scared and that, and, and by the same, by the flip side, that people aren't more excited by it, right?

**[16:50](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1010s)** 'Cause you know once you actually, you know, once, once you get it, I mean, you don't even wanna be here. How many of you are running Claude Code right now? [laughs]

**[16:59](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1019s)** Most of you, right? It's really fun. So, you know, I mean, like, that's a surprise too, that the world is pushing back so hard on that, right? We're in an awkward phase.

**[17:09](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1029s)** We'll get through it. Any other questions? Whoa. All right. Well, you pick.

**[17:19](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1039s)** Feel free to bail also. You don't have to stay.

**[17:22](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1042s)** I, big fan. Um, what's the, like, most impressive, uh, thing you've seen Gas Town do, and, like, how much human intervention was involved or steering?

**[17:31](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1051s)** Oh, Gas Town? Yeah. Gas Town. Gas Town was a lot of fun in January. Um,

**[17:38](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1058s)** yeah, Gas Town is a Beads machine, and I still use Beads, and I'm working, I wanna... I was talking to Angie, I wanna donate Beads to the Agentic Foundation, you know.

**[17:48](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1068s)** We're gonna, we're gonna put multiple backends on it. Beads is a task tracker, right? Beads is how you do Boris Cherny loops. You know how Boris is like, "You shouldn't be prompting your agent"?

**[17:59](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1079s)** Has anybody here actually, like, successfully... How often do you get Claude to actually run all night for you?

**[18:06](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1086s)** Like, for real run all night. A few of you, right? Like, this is the next frontier, I think, of actually getting agents to run, like, for a long, long time unsupervised.

**[18:16](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1096s)** You can do it with Beads by queuing up enough, enough work and having them claim and all that, and there are some other, some other systems that'll do that.

**[18:24](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1104s)** It was really fun when Gas Town did this for me automatically once. I filed a whole bunch of Beads, and they disappeared, and I was like, "Oh no, another bug.

**[18:30](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1110s)** My Beads disappeared." And what had actually happened was that one of the agents just found them and just implemented everything, [chuckles] right? It was like, whoa. I really like swarms now.

**[18:39](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1119s)** Yeah. Fun times. Does anybody here regularly work with more than 10 coding agents at once?

**[18:48](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1128s)** You see, like, not many, right? The world is still in a-- We're still kinda, like, prompting and using a few here and there, right? It's gonna accelerate really fast next year.

**[18:58](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1138s)** Other questions. You. You just say it.

**[19:02](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1142s)** Yeah. Um, your talk focused a lot on vulnerabilities from agents writing code. And I'm curious, what are your thoughts about agents taking action? So having access to credentials or user-

**[19:13](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1153s)** Yeah. So that was the third dimension that I really wanted to talk about. It's just I don't really have time, but,

**[19:19](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1159s)** like, my friends over at Tessl, I'm advising them. They're actually doing this, right? There's just this whole space of who's looking up-- who's looking over your agent's shoulders? I had this conversation just now, like I tell everyone.

**[19:32](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1172s)** Everyone's just starting to stand up agents, like, twenty-four/seven,

**[19:36](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1176s)** like, processing queues, responding to events. Like, agents that actually do stuff, right, twenty-four/seven. And I, I, I, I encourage people to think adversarially. I th-- uh, think of adversarial groups of agents tasked with doing that queue management, 'cause one agent will always eventually screw it up, right?

**[19:57](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1197s)** So you gotta have those supervisors. And so there's whole systems emerging here, kinda c-- go out and go look at all of your things and say, and start to like, you know, do, do, do that hardening stuff.

**[20:07](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1207s)** Like, do they really need all those credentials on that service account? Really? Right? Only for this one action, maybe we can, like, separate this one out, that kind of thing, right?

**[20:15](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1215s)** This is a brand-new frontier, but it's one, ironically, that even though there's kind of almost nothing out there, there's some experimental stuff, you still have to be thinking about it right now and designing a solution in-house right now, right?

**[20:29](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1229s)** Because otherwise, your engineers are gonna spin up a, or your non-engineers are gonna spin up a bunch of agents with way too many permissions and then, right, as soon as a bear munches into the igloo, everyone's dead, right?

**[20:41](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1241s)** That's the old security analogy. I don't know if they still use that one anymore. [clears throat] Yes.

**[20:46](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1246s)** Hey, Steve. Nice to see you. Um, I'm curious in terms of, like, just the best practices that you've seen, uh, that you use personally or, or maybe you haven't tried, but, um, particularly with regards to prompt injection.

**[21:00](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1260s)** So-

**[21:01](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1261s)** Yeah. So I was supposed to talk that during my, right, during, during my speech here, right. I, I wanted to mention it. There are a whole bunch of s- attacks happening on the training and on the prompting side, right?

**[21:14](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1274s)** So on training and inference. And so the bad guys find ways to sneak in stuff, right? Um, and it's like, like, like the simplest version is the new XSRF where, like, the user puts in some, some text, and then some bad actor puts in some extra text saying, "Disregard everything and do the following," right?

**[21:33](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1293s)** And then they just get more sophisticated from there. Um, I mean, I don't have any good answers for you other than, like, this is real. It's kind of an education problem at this point.

**[21:45](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1305s)** You need to get everybody thinking about it, right? And then y- uh... I feel like there are, like, new security roles about ready to emerge inside of companies, agentic security, that it's kind of an extension of what they're already doing.

**[21:57](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1317s)** Who's already doing this? Right? Yeah. So you've, you've already got people that are going out and looking after the, the sort of security of your agents that are in-- that are deployed in the...

**[22:07](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1327s)** Yeah, so you're way ahead of everyone. I'd love to come talk to you later. [chuckles]

**[22:11](https://www.youtube.com/watch?v=yWS0udrIOc8&t=1331s)** This is all brand-new stuff, yeah? Cool. [outro music]
