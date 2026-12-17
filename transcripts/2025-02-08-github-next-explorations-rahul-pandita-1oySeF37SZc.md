---
title: "GitHub Next Explorations: Rahul Pandita"
video_id: "1oySeF37SZc"
url: "https://www.youtube.com/watch?v=1oySeF37SZc"
upload_date: "2025-02-08"
date_precision: "exact"
duration: "18:18"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3340
---

# GitHub Next Explorations: Rahul Pandita

[Watch on YouTube](https://www.youtube.com/watch?v=1oySeF37SZc) · uploaded 2025-02-08 · 18:18 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1oySeF37SZc-github-next-explorations))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1oySeF37SZc&t=0s)** [on-hold music] My name is Rahul Pandita, and I am a researcher at GitHub Next.

**[00:19](https://www.youtube.com/watch?v=1oySeF37SZc&t=19s)** Uh, and today we're gonna talk about some of the GitHub Next explorations. Uh, now, before we begin, who among you have heard of GitHub Next?

**[00:28](https://www.youtube.com/watch?v=1oySeF37SZc&t=28s)** Oh, cool. Quite a few of you. That will make it go much easier and much faster. All right. For those of you who don't know us, we are, uh, about 20 bunch of researchers, senior-ish level, uh, developers, and mostly code build-- uh, tool builders, uh, who work outside of the regular product, uh, and report directly to our

**[00:50](https://www.youtube.com/watch?v=1oySeF37SZc&t=50s)** CEO, uh, and that's by design. And, and our goal is to explore the future of software engineering like you all are doing in, in your day-to-day jobs. And the-- and, and the reason for exploring that is that, like, once we do our explorations, we toss it on and we pass it on our learnings to the product and

**[01:10](https://www.youtube.com/watch?v=1oySeF37SZc&t=70s)** development teams so that they can build really compelling products like the Copilot that you all have used, hopefully at some point of time. As an aside, uh, for people who are following us on Twitter, uh, I don't look anything like my picture over here.

**[01:24](https://www.youtube.com/watch?v=1oySeF37SZc&t=84s)** I'm the one in the green background. But we do have Devin in our team. He's not an automated AI. He's a very real person, and he looks exactly like the person on the top right corner on that slide.

**[01:35](https://www.youtube.com/watch?v=1oySeF37SZc&t=95s)** All right. Since we have gotten that out of the way, let's talk about-- let's get back to the future of software engineering with regards to gen, gen AI. So here's what Andrew Ng, uh, who single-handedly trained a whole generation of machine learning engineers, uh, has to say about, uh, AI.

**[01:55](https://www.youtube.com/watch?v=1oySeF37SZc&t=115s)** That it's just as electricity. It's the new electricity. It's gonna transform the software development and almost every other field, just like electricity did a hundred years ago.

**[02:06](https://www.youtube.com/watch?v=1oySeF37SZc&t=126s)** So what does that mean? Here's a picture of what a manufacturing facility looked like before electrification. There used to be a giant, uh, mostly coal-powered steam turbine or steam engine located centrally, which used to turn these giant, uh, giant shafts, which will turn these auxiliary shafts, so forth and so on, and individual workers would connect to these

**[02:29](https://www.youtube.com/watch?v=1oySeF37SZc&t=149s)** shafts using the belt and pulley system, right? And, and these engines were, like, really, really huge. So, so it was the workers. The whole architecture of the factory were designed around this steam engine.

**[02:41](https://www.youtube.com/watch?v=1oySeF37SZc&t=161s)** And, and the whole workflow was around the steam engine. And, and it was the workers who were working around the technology rather than the technology working for people, right?

**[02:54](https://www.youtube.com/watch?v=1oySeF37SZc&t=174s)** And along in nineteen-- uh, eighteen eighty came these electric motors, uh, and, and they had the potential to revolutionize, uh, the, the manufacturing sector. Why? Because unlike steam engines or steam, uh, motors, they retained their efficiency when they were smaller, right?

**[03:11](https://www.youtube.com/watch?v=1oySeF37SZc&t=191s)** Even-- So, so you could basically redesign the entire factory floor plan. So we would think that, wow, this is great, and everyone would jump on this. But it was not until nine- nineteen twenties where these became the mainstream.

**[03:26](https://www.youtube.com/watch?v=1oySeF37SZc&t=206s)** So early eighteen eighties to late nineteen twenties. What was happening about these forty years? What was happening was exploration and experimentation. People were trying to figure out, uh, how to use this technology, how to make it better, how to de-risk it to a point that,

**[03:45](https://www.youtube.com/watch?v=1oySeF37SZc&t=225s)** that the use of this technology becomes the norm rather than the exception. And that's what we do at GitHub Next, right? Our charter is to explore the future of software engineering, and with the emphasis on the word explore, right?

**[03:59](https://www.youtube.com/watch?v=1oySeF37SZc&t=239s)** Because if we knew what the future of software engineering in context of AI looks like, we would just build it. That's more efficient. But unfortunately, we do not. So what we have to resort to is exploration.

**[04:10](https://www.youtube.com/watch?v=1oySeF37SZc&t=250s)** We just try out different things, rapidly prototype, experiment, and figure out whether something works or not. And if it works, then we put it out in front of our customers or end, end users, and we learn from them, and then we finally transform into a product.

**[04:25](https://www.youtube.com/watch?v=1oySeF37SZc&t=265s)** Oftentimes, an idea begins as inside our Next, uh, as a functional prototype, which goes through heavy dogfooding inside the Next team. If it survives that, then we move on to the next level of dogfooding that is inside the company.

**[04:39](https://www.youtube.com/watch?v=1oySeF37SZc&t=279s)** If it survives that, then we move on to the next level, which is releasing it as a tech preview, uh, to other early adopters. We learn from that. If it survives that, then it may have a chance to become a product like that, a product in the future.

**[04:52](https://www.youtube.com/watch?v=1oySeF37SZc&t=292s)** And we can kill or we can shelve any of these exploration at any point of time if we are not getting the right signal so that we can explore other areas.

**[05:01](https://www.youtube.com/watch?v=1oySeF37SZc&t=301s)** We did that with the Copilot. So yes, Copilot started off as a Next experiment, and since that we have created many other experiments like Copilot for CLI, Copilot Voice, GitHub Blocks, Spec Lang, so forth and so on.

**[05:15](https://www.youtube.com/watch?v=1oySeF37SZc&t=315s)** A lot of these have transformed into a product of their own, so you can see some of them as, uh, GitHub product offerings. A lot of them have been absorbed into existing products, uh, and, and you will see them as a part of the existing products.

**[05:30](https://www.youtube.com/watch?v=1oySeF37SZc&t=330s)** And a significant number of them have been shelved. We've learned what we learned from those experiments and figured out that this is not the right time for that kind of exploration, or the exploration itself was flawed.

**[05:39](https://www.youtube.com/watch?v=1oySeF37SZc&t=339s)** So-- But we learned from them, and we will keep that learning and use that in our next, uh, Next explorations.

**[05:48](https://www.youtube.com/watch?v=1oySeF37SZc&t=348s)** So that was an overview of GitHub Next, and today I'm gonna talk about two sp- uh, specific explorations. Uh, one is the Next Edit Suggestions and the Copilot Workspace that are currently active, uh, from, from GitHub Next perspective.

**[06:01](https://www.youtube.com/watch?v=1oySeF37SZc&t=361s)** And, uh, specifically, I'm talk-- I'm gonna talk about what their motivations was and, and how they came to be and what are the future plans for that.

**[06:09](https://www.youtube.com/watch?v=1oySeF37SZc&t=369s)** So first off, uh, Copilot Next Edit Suggestions, right? So what if-- It started off with this question: What if ghost text could be more intelligent, right? So we all know what Copilot does.

**[06:22](https://www.youtube.com/watch?v=1oySeF37SZc&t=382s)** Uh, it provides you the code completions in your current context, right? While it's, like, really, really good at creating new code, but that's not what we all do, right?

**[06:33](https://www.youtube.com/watch?v=1oySeF37SZc&t=393s)** We, we, we almost always edit existing code, which involves, uh, editing, adding, deleting lines at multiple locations in a program, right? What if ghost text was good at that as well?

**[06:46](https://www.youtube.com/watch?v=1oySeF37SZc&t=406s)** And that's what this exploration is. We call it Next Edit Suggestions, which provides you suggestions not only at the current cursor level, but provides you suggestions what else needs to change in a program.

**[06:57](https://www.youtube.com/watch?v=1oySeF37SZc&t=417s)** But enough talking. Let's jump onto a demo.

**[07:02](https://www.youtube.com/watch?v=1oySeF37SZc&t=422s)** Right. Here, I am going to add this parameter in this Python program, and the next edit suggestion automatically picks it up and says that, "Hey, you need to update your method definition."

**[07:13](https://www.youtube.com/watch?v=1oySeF37SZc&t=433s)** Once we update the method definition, it says that, "Hey, you need to add these, uh, these, these arguments." And once that has been updated, then it will go back and say, "Hey, uh, now the code document, uh, is not, is not in line with what the code is actually doing," and it goes ahead and edits that and

**[07:29](https://www.youtube.com/watch?v=1oySeF37SZc&t=449s)** updates that as well. And the same thing repeats when I add one more, uh, parameter.

**[07:39](https://www.youtube.com/watch?v=1oySeF37SZc&t=459s)** All right. So that was Copilot Next, uh, Edit Suggestions experiment. Uh, we are-- we're still not ready yet. We are still, uh, experimenting with a bunch of other stuff like, you know, uh, is the ghost text completion the right, uh, modality for it, or do we need to figure out a bit differ-different way of presenting those suggestions?

**[08:01](https://www.youtube.com/watch?v=1oySeF37SZc&t=481s)** What if the location of the next edit is not visible in the current viewport, or what if the location is in a file that is not even open in an editor?

**[08:11](https://www.youtube.com/watch?v=1oySeF37SZc&t=491s)** Uh, most importantly, we are also working on fine-tuning the models specifically for this use case, the idea being that, like, if we want the next edit suggestions to be, uh, accurate, and we want it to be very useful, then the suggestions needs to be on point.

**[08:25](https://www.youtube.com/watch?v=1oySeF37SZc&t=505s)** And once we are done with these further sub-explorations, and we feel that it has gotten through our internal dogfooding standard, Next Edit Suggestions would be coming out either as a standalone, uh, tech preview from Next or as a part of an existing Next product, uh, sometime in your IDE, uh, in next few months.

**[08:45](https://www.youtube.com/watch?v=1oySeF37SZc&t=525s)** All right. So there was code completions. But let's move from the code completions to the task completions land. Uh, why do we ask? Why, why move to the task completions?

**[08:55](https://www.youtube.com/watch?v=1oySeF37SZc&t=535s)** It just turns out, uh, that while code is, like, an important artifact, uh, that comes out of software development, but it's not the only artifact. Software development involves this inner loop where you begin with a task.

**[09:08](https://www.youtube.com/watch?v=1oySeF37SZc&t=548s)** The idea is, like, what am I supposed to do? Uh, how am I-- Uh, what, what is the specific thing that I'm trying to do? And followed by, uh, how do I go about doing that thing?

**[09:18](https://www.youtube.com/watch?v=1oySeF37SZc&t=558s)** What are the frameworks that are at my disposal? What are the programming languages that are at, that are at my disposal? What are the kind of, uh, what, what is the existing code that's there?

**[09:27](https://www.youtube.com/watch?v=1oySeF37SZc&t=567s)** What-- How do I write a new code that is consistent with those codes? So that's becomes a sort of a specification. And once you understand where you are, then you sort of try to decide, like, where am I going with it?

**[09:37](https://www.youtube.com/watch?v=1oySeF37SZc&t=577s)** Like, how does the final product look like? Once you have zeroed in on that, then you go about what specific file changes do I need to make to, to, to get to that final product, and that sort of becomes a plan.

**[09:49](https://www.youtube.com/watch?v=1oySeF37SZc&t=589s)** And once you get to the plan, then you go to the implementation part. And that forms this loop of software development, and we call it inner loop, and we would like the AI to be helpful in all those aspects of that inner loop, and that's why we built Copilot Workspace.

**[10:04](https://www.youtube.com/watch?v=1oySeF37SZc&t=604s)** And mind you, like all Next explorations, it did not start as Copilot Workspace. It started as individual explorations. For instance, we started to figure out, can we use natural language to, as a functional specification of programs?

**[10:16](https://www.youtube.com/watch?v=1oySeF37SZc&t=616s)** So there is a Spec Lang exploration. We, in parallel, we were trying to figure out if we can improve the code completions by providing, re-prompting the model with the runtime information.

**[10:26](https://www.youtube.com/watch?v=1oySeF37SZc&t=626s)** And all of those things combined, and with the user feedback, combined into this one bigger exploration called Copilot Workspace. And we were also talking to our users. Like, we, we wanted to talk to developers, and we wanted to ask that, "Hey, we are building this thing.

**[10:40](https://www.youtube.com/watch?v=1oySeF37SZc&t=640s)** How would you like AI to support you? What are your major pain points?" And one-- And a few things became very, very clear while talking to our users, right?

**[10:49](https://www.youtube.com/watch?v=1oySeF37SZc&t=649s)** So first thing is that the most, uh, difficulty that people faced was getting started on a task. Like, how do I... I know that a issue is assigned to me, how do I get started on it?

**[10:59](https://www.youtube.com/watch?v=1oySeF37SZc&t=659s)** Followed by, how do I trust the output of the AI? I don't trust it. And more importantly, they figured out that problem-solving is what software development is about, and I-- they would like to retain that problem-solving, uh, aspects of it.

**[11:11](https://www.youtube.com/watch?v=1oySeF37SZc&t=671s)** And they would like the help of AI in the form of a thought partner or a sparring partner or a second brain which they can collaborate with to solve a problem.

**[11:20](https://www.youtube.com/watch?v=1oySeF37SZc&t=680s)** And lastly and most importantly, they would like to retain control. Developers are in control, not the other way around. And with this feedback,

**[11:30](https://www.youtube.com/watch?v=1oySeF37SZc&t=690s)** we built Copilot Workspace. So what is it? It allows you to s-- It simplifies getting started, so one-click proposal on, on your tasks. It has a built-in runtime that allows you to ver-quickly verify what the, the code that has been provided by the AI.

**[11:46](https://www.youtube.com/watch?v=1oySeF37SZc&t=706s)** It has an environment which is built for iteration, so if you feel that AI is going in the wrong direction, you can just go and quickly correct it. And most importantly, it is designed for collaboration, so you can just share, uh, your code or your work as a part of the GitHub pull request, or you can share

**[12:00](https://www.youtube.com/watch?v=1oySeF37SZc&t=720s)** your work or share your workspace with your colleagues if you're not comfortable with it. But let's-- Enough talking. Let's just get into a demo about it, right? So this is Monaspace, which is another GitHub exploration.

**[12:14](https://www.youtube.com/watch?v=1oySeF37SZc&t=734s)** So if we are to write code, let's write code in style, and these are the four f-- uh, is a family of Monaspace fonts that has been released by GitHub.

**[12:21](https://www.youtube.com/watch?v=1oySeF37SZc&t=741s)** And, and this is a website that outlines a bunch of, uh, features of these fonts.

**[12:28](https://www.youtube.com/watch?v=1oySeF37SZc&t=748s)** And over here, somewhere over here, is this playground which says that, uh, h- that here are how the syntax highlighting looks across different languages. Notice that it is missing Rust, and Rust appears to be the next cool thing that all the cool kids are doing, so we would like to update this Monaspace website with a Rust example

**[12:46](https://www.youtube.com/watch?v=1oySeF37SZc&t=766s)** as well. So how do I get started?

**[12:50](https://www.youtube.com/watch?v=1oySeF37SZc&t=770s)** So I've created this issue, or somebody has created this issue, it just happens to be me for the purpose of this demo, that I would like to create... I would like to add a Rust example to the font play-playground.

**[13:02](https://www.youtube.com/watch?v=1oySeF37SZc&t=782s)** And I can just click this button over here, and it will open the Copilot Workspace for me. And through the magic of caching, you can see that it quickly generates the specification and propo-- uh, current specification and the proposed specification.

**[13:18](https://www.youtube.com/watch?v=1oySeF37SZc&t=798s)** Uh, why caching? Uh, because I had to finish this demo in time. But trust me, it's not a matter of hours, it does happen in a matter of minutes, right?

**[13:26](https://www.youtube.com/watch?v=1oySeF37SZc&t=806s)** And, and for the, those of you who are interested, I would like to do a live demo for you in the Microsoft booth after this talk. All right. So what is the current specification?

**[13:34](https://www.youtube.com/watch?v=1oySeF37SZc&t=814s)** It just goes and figures out, does the website have this playground that contains a, a Rust package? And it says it doesn't, and it goes to the target state.

**[13:43](https://www.youtube.com/watch?v=1oySeF37SZc&t=823s)** Would, where would the target, what does the target state look like? And it would say that, yes, the website will have the specific package for syntax highlighting, the website will have, uh, this package in, in package.json, and then I will update a bunch of other files.

**[13:58](https://www.youtube.com/watch?v=1oySeF37SZc&t=838s)** It looks nice, and I'll go and generate a plan for it. Again, through the magic of caching, a plan has been generated, and it will tell you that these three files, these three files need to be updated.

**[14:07](https://www.youtube.com/watch?v=1oySeF37SZc&t=847s)** And I will... It, it appears that this seems to be at the right level of modality, then I will go ahead and implement it. And yes, magic of caching again.

**[14:16](https://www.youtube.com/watch?v=1oySeF37SZc&t=856s)** What we see is the files that are over here. Uh,

**[14:21](https://www.youtube.com/watch?v=1oySeF37SZc&t=861s)** now, this seems nice and, but what about the iterate part? What you can do is, at any given point or time, if you feel that something is not right, you can just go ahead and say that, "Okay, add Rust to the language mappings," and say, "Add code

**[14:38](https://www.youtube.com/watch?v=1oySeF37SZc&t=878s)** documentation." And you can edit at any given point of time. And what you can also do is that you can edit via chat over here, and you can say that, "Hey, I want to edit this one specific location.

**[14:49](https://www.youtube.com/watch?v=1oySeF37SZc&t=889s)** How do I go about in doing this?" I'm not gonna do this because it's gonna go through the whole iteration loop, and then the illusion of the caching will break, and it will take a lot of time.

**[14:59](https://www.youtube.com/watch?v=1oySeF37SZc&t=899s)** But I would like to do, show that in live demos afterwards. But how do I trust whether this is in fact the right thing? So I will open up this integrated terminal and I will say, uh,

**[15:12](https://www.youtube.com/watch?v=1oySeF37SZc&t=912s)** install and run this repo. All right. So what's gonna happen is, uh, that a suggestion is gonna load, and apparently not the right thing. But I can quickly go and edit it and say that, all right, this is the command that I'm specifically looking for, and I can go and run.

**[15:35](https://www.youtube.com/watch?v=1oySeF37SZc&t=935s)** Now, this will run this command in an actual terminal, and we'll see the output in some, some point of time. Uh, and, and you can see that actually this, this code does compile.

**[15:45](https://www.youtube.com/watch?v=1oySeF37SZc&t=945s)** What we also have is a preview. What we can do is open the live preview. I don't trust it. It's, uh, it will say that it's just gonna be a second, but it takes longer than that while that loads.

**[15:58](https://www.youtube.com/watch?v=1oySeF37SZc&t=958s)** What are the other things? Uh, one of the things that you would say is that, "Hey, you wrote a very simple command at the terminal. You said npm. You could actually type that thing in the terminal."

**[16:05](https://www.youtube.com/watch?v=1oySeF37SZc&t=965s)** And yes, you're right, I can type that thing. But think about that in a mobile setting, when you can open Copilot Workspace in a mobile plat-- uh, in, in on your phone.

**[16:13](https://www.youtube.com/watch?v=1oySeF37SZc&t=973s)** It becomes very tedious to type those symbols, right? And if you have used the, the mobile keyboard, it's not very useful for that. So what I'm gonna... So, so that's why we use this natural language way of, uh, writing these commands in the terminal, uh, so that it can help you when you're on the go.

**[16:31](https://www.youtube.com/watch?v=1oySeF37SZc&t=991s)** It can c-- it synthesizes commands. And hopefully the website has loaded, and there is a Rust example, right? Cool.

**[16:42](https://www.youtube.com/watch?v=1oySeF37SZc&t=1002s)** That was a demo and- [audience applauding] Thank you. We are working... We are not stopping there. We are working on bunch of these improvements, and I can talk about these improvements, uh, on one-on-one basis with you.

**[16:53](https://www.youtube.com/watch?v=1oySeF37SZc&t=1013s)** And, uh, and, and you already saw some of the improvements, like the runtime support to synthesize the terminal commands and, and faster file completions using, uh, to, to make the Copilot Workspace better.

**[17:05](https://www.youtube.com/watch?v=1oySeF37SZc&t=1025s)** But there are other Next explorations that are also active, like how do we rethink the developer learning with AI, and how does the code review change if majority of the code that, that is now being written is by AI?

**[17:15](https://www.youtube.com/watch?v=1oySeF37SZc&t=1035s)** So what does that mean? And some of these explorations will, will work out, and some of these exploration we will see as tech previews, and some of these exploration we'll kill because we don't know where they're going.

**[17:24](https://www.youtube.com/watch?v=1oySeF37SZc&t=1044s)** So in summary, I'm saying that we do not know what the future of AI is, but what we know is explorations is the way to get it. And with all your help, we'll jointly explore the space so that we don't have to wait, like electricity, we don't have to wait for forty years to get to a place

**[17:40](https://www.youtube.com/watch?v=1oySeF37SZc&t=1060s)** where, to, to get to a place with software development where we enjoy the benefits of AI. You have been a lovely audience. That is my time. I really appreciate you.

**[17:49](https://www.youtube.com/watch?v=1oySeF37SZc&t=1069s)** And if you have more questions, if you want to have live demos, I'm available in the Microsoft booth, uh, in like two salons over that side. Thank you so much. [upbeat music]
