---
title: "Move Fast Break Nothing: Dedy Kredo"
video_id: "oJz4wveQ4oM"
url: "https://www.youtube.com/watch?v=oJz4wveQ4oM"
upload_date: "2023-11-08"
date_precision: "exact"
duration: "13:01"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1585
---

# Move Fast Break Nothing: Dedy Kredo

[Watch on YouTube](https://www.youtube.com/watch?v=oJz4wveQ4oM) · uploaded 2023-11-08 · 13:01 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/oJz4wveQ4oM-move-fast-break-nothing))

## Transcript

**[00:00](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=0s)** [upbeat music] Hey, good morning, everyone.

**[00:18](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=18s)** Let's take a step... Let's start by taking a step back. Uh, remember GANs, generative adversarial networks. They represented a very compelling architecture, in my opinion. Two neural networks working hand-in-hand, one generating and one is the critic, in order to generate high-quality outcomes.

**[00:41](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=41s)** Then came transformers that changed everything. We dropped the adversarial and the focus became solely on the generative,

**[00:51](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=51s)** and they became the state-of-the-art for a variety of use cases.

**[00:57](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=57s)** But code is very, very nuanced. We believe that in order to generate code that actually works as intended, the right architecture is actually GAN-like architecture.

**[01:11](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=71s)** And what I mean by is that... by that is not the actual neural network, it's the system. It's the concept of having two different components, one focused on the code generation piece and one that serves as the critic.

**[01:26](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=86s)** We call it the code integrity component. It actually analyzes the, the outcomes, the generation of the code gen, uh, component, and it reviews it, it analyzes it. It tries to figure out all the different edge cases in order to generate high-quality code that works as intended based on the developer's actual intent.

**[01:50](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=110s)** This is our focus at CodiumAI, on the critic piece. We help developers understand the behaviors of their code.

**[02:00](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=120s)** We believe that behavior coverage is a more useful metric than actual code coverage. We help them generate tests for these behaviors, enhance their code, and review their code,

**[02:13](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=133s)** and we do that throughout the developer life cycle, leveraging our IDE extensions for both JetBrains and VS Code

**[02:21](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=141s)** and our Git plugin. And then soon in the future, in the near future, we will also offer APIs for this to be able to be embedded in various agents.

**[02:36](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=156s)** So we're gonna focus the majority of the time in a live demo,

**[02:41](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=161s)** which is a risky thing to do in this, uh, situation here, but, uh, let's go for it.

**[03:00](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=180s)** Okay, I'm here in my VS Code. I have the CodiumAI extension installed. Uh, we now have, uh, around two hundred thousand, uh, installs across both JetBrains and VS Code.

**[03:10](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=190s)** I have here an open source project that's called AutoScraper. Um, it's basically a scraping class that automates the process of generating the rules for scraping information from websites. It's a very cool project.

**[03:25](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=205s)** It has more than five thousand, uh, GitHub stars. But the problem is that it doesn't have any tests, so it's very hard to make changes to a project where it doesn't have any, any tests because there's nothing that protects you from making changes.

**[03:42](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=222s)** So I'm gonna go ahead here and trigger CodiumAI on this class. This is a six hundred-line class, complex code, and you can see that I can trigger CodiumAI either on the class level or at the method level.

**[03:56](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=236s)** So I'm starting on the class. I'm actually gonna re-trigger it.

**[04:00](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=240s)** Um, the first thing that happens is that Codium analyzes the class.

**[04:06](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=246s)** It basically maps out different behaviors, and it starts generating tests. You can see it starts, uh, streaming the test. I already have one, one, two. I'm getting more tests.

**[04:16](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=256s)** You can see some of them are quite complex.

**[04:20](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=260s)** It also generate the code explanation, detailed code explanation that shows me how this class actually works, the example usage, the different components, the methods. Uh, very detailed.

**[04:33](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=273s)** And then I have all the... all my tests.

**[04:40](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=280s)** As you can see, we look at different, uh, examples, both happy path, edge cases, variety of cases.

**[04:56](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=296s)** Okay, so here I have the different behaviors

**[04:59](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=299s)** that were generated. Now, this is crucial. We're basically mapping the different behaviors of this class, doing both happy path, edge cases, and for each one of them, we can drill deeper down and see the sub-behaviors below them.

**[05:13](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=313s)** And we can generate tests for any one that is important for us. So let's pick a few and add additional tests.

**[05:19](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=319s)** Let's pick some, uh, uh, edge cases as well. Let's generate test here. Maybe here we'll generate another one for an edge case.

**[05:30](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=330s)** And you can see it's very simple. A few clicks and I'm having a... and I have a test suite that is built out. I already have nine tests here.

**[05:38](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=338s)** The next step will be to run these tests, so let's go ahead and do that.

**[05:47](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=347s)** So I'm hitting Run & Autofix. You can see some of these very complex tests are actually passing.

**[05:54](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=354s)** And here I have a test that actually failed. What happens in a failure is that the model actually analyzes, reflects on the failure, and then it tries to generate a fix in an automated manner.

**[06:07](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=367s)** So we have a fix, uh, generated. And now it's gonna be run.

**[06:15](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=375s)** And it passed on the second try. So this is a, this, this chain of thought, this reflection process in order to get to a high-quality test suite.

**[06:26](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=386s)** Okay. So I'm gonna start with these eight tests. Let's open them as a file.

**[06:34](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=394s)** I'm gonna save them in my project. And done.

**[06:51](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=411s)** I have a test suite that now protects me.

**[06:54](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=414s)** So now I'm gonna go ahead and take the next step. Let's use CodiumAI to actually enhance this code

**[07:02](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=422s)** now that I have a test suite that protects me. So I'm gonna choose a method here, the build method, that has a lot of the main functionality of the class.

**[07:13](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=433s)** I'm gonna trigger CodiumAI on that. And now let's focus on the code suggestions component of CodiumAI.

**[07:24](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=444s)** So Codium analyzes this code, and it basically recommends different improvements, enhancements. And these are deep enhancements. We're not talking about linting or, or things like that. We're talking about things related to performance, security, best practices, readability.

**[07:45](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=465s)** So I'm gonna look at these. Let's, uh, choose one that, uh, makes sense. Maybe the first one that looks quite important for performance. Basically, it recommends to replace, um, the hashlib with, uh, BLAKE3.

**[08:01](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=481s)** I'm gonna prepare the code changes and apply it to my code.

**[08:09](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=489s)** And now I can save this. But remember, now I have a test suite. So now actually, I can actually go to my test suite

**[08:19](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=499s)** and run it. And of course, it broke on me for some reason, as things happen in a demo. But,

**[08:31](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=511s)** uh, let's see this again. Okay. I have one test that failed.

**[08:42](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=522s)** I'm gonna ignore that for now. [laughs] Okay. So let's continue.

**[08:54](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=534s)** I created my test suite. I, I enhanced my code. The next step would be to prepare for my PR. So I'm gonna go ahead here and commit these changes.

**[09:09](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=549s)** And I'm gonna go to the CodiumAI PR Assistant, and I'm gonna do a /commit to get a commit message.

**[09:19](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=559s)** And now I have a commit message, so I can commit.

**[09:27](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=567s)** And now that I committed my changes, I can then go ahead to the last step

**[09:32](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=572s)** and prepare for the PR. So I'm gonna do a /review.

**[09:37](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=577s)** Um, and that's basically a review process that CodiumAI would do, and it will try to see if there's any issues, anything I may have missed. It will summarize the PR.

**[09:47](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=587s)** It will give it a score. And then we can see, um, if there's anything that I maybe I have missed here. Let's take a look.

**[09:55](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=595s)** So this is the main theme of the PR. We can see that it's tests. You can see that it's, it's basically telling me that it's pretty well-structured.

**[10:06](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=606s)** Let's let it continue. But it says that it does introduce a, a potential security vulnerability. So I'm gonna do /improve to try to fix that.

**[10:20](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=620s)** And it looks like I forgot an API key in my code.

**[10:27](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=627s)** So CodiumAI will then, uh, suggest a fix for this, and I can actually see the API key in my code.

**[10:39](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=639s)** Let's give it a second. Looks like... I'm gonna do it again.

**[10:54](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=654s)** And this is where I actually have the API key in my code.

**[10:59](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=659s)** The network is bad in this room.

**[11:01](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=661s)** Yeah. No, here we go. So basically, it's saying, uh, here's the API key. I'm gonna click on this, and it will launch me to where I actually forgot the API key.

**[11:11](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=671s)** Forgot the API key. Um, and this is the actual fix.

**[11:16](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=676s)** So, uh, with that, uh, I'm gonna conclude the demo so we can go back to the slides.

**[11:23](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=683s)** So we're able to see how we were able to, uh, use CodiumAI to map our behaviors, to generate tests, to review our code, and to do it throughout the entire life cycle.

**[11:32](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=692s)** We also have, as I mentioned, a Git plugin that enables us to do that inside of GitHub as well. I'm going to end, um, with a personal note.

**[11:45](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=705s)** So we're a company that is based in Israel. While we were on the plane on the way here, the Hamas terrorist organization launched a vicious attack on Israel.

**[11:57](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=717s)** The Hamas terrorists are not humans. They, they are animals.

**[12:04](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=724s)** Maybe not even animals. They entered into towns. They slaughtered men, women, and children. Innocent people in their home. And abducted many

**[12:20](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=740s)** into the Gaza Strip. This is a picture that my co-founder and CEO, Itamar, sent me.

**[12:29](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=749s)** He left his eight-month-pregnant wife at home and is now in military reserve duty. In the screen,

**[12:37](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=757s)** you can see a chart that shows the CodiumAI usage constantly increasing.

**[12:43](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=763s)** Behind it is his rifle. We will prevail.

**[12:49](https://www.youtube.com/watch?v=oJz4wveQ4oM&t=769s)** Thank you. [audience applauding] [upbeat music]
