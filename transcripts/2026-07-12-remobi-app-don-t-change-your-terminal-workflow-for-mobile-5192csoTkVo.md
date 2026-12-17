---
title: "remobi.app: Don't change your terminal workflow for mobile"
video_id: "5192csoTkVo"
url: "https://www.youtube.com/watch?v=5192csoTkVo"
upload_date: "2026-07-12"
date_precision: "exact"
duration: "9:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1676
---

# remobi.app: Don't change your terminal workflow for mobile

[Watch on YouTube](https://www.youtube.com/watch?v=5192csoTkVo) · uploaded 2026-07-12 · 9:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/5192csoTkVo-remobi-app-dont-change-your-terminal-workflow))

## Transcript

**[00:00](https://www.youtube.com/watch?v=5192csoTkVo&t=0s)** [upbeat music] Hello everyone.

**[00:18](https://www.youtube.com/watch?v=5192csoTkVo&t=18s)** Um, so yeah, my name's, my name's Connor Adams, and I'm here to present to you Remobi. A little change of schedule here, so you might, might not be expecting this.

**[00:28](https://www.youtube.com/watch?v=5192csoTkVo&t=28s)** Um, so who here uses, checks on their agents on their phone?

**[00:36](https://www.youtube.com/watch?v=5192csoTkVo&t=36s)** Okay. Who here would like to, but doesn't? Okay. Yeah. I- I'm always actually torn about whether or not it's a great idea or not. I'm thinking, I'm out, you know, out and about, may- might even be some nice weather, uh, out with my friends and family, and then I get this sort of compulsion to check on my

**[00:54](https://www.youtube.com/watch?v=5192csoTkVo&t=54s)** agents. Are they, are they working well? Do I need to steer them? Do they need me? And so, rightly or wrongly, th- there are plenty of apps for it.

**[01:02](https://www.youtube.com/watch?v=5192csoTkVo&t=62s)** So before I show you mine, why have I built one? Well, one, because I've got AI psychosis, of course, and you just must build apps. But the thing I wanted didn't really exist.

**[01:12](https://www.youtube.com/watch?v=5192csoTkVo&t=72s)** So there's, there's Claude, uh, there's Happy, which does Claude Code, and it's got a nice native moto- uh, mobile app, but it only works with, uh, Claude Code. And also, it has some relay server that I'm not sure I really trust.

**[01:28](https://www.youtube.com/watch?v=5192csoTkVo&t=88s)** Um, fine. Uh, what other options do we have? Another Claude Code option. Well, you can use the inbuilt thing and it will, uh, you press a manual handoff, and it will hand off your session to the mobile app.

**[01:42](https://www.youtube.com/watch?v=5192csoTkVo&t=102s)** That's cool. Um, but it means that you have to manually hand over, and also, it means that you can't use Codex or something else. Or Pi. Um, or there's just-- What about just having a,

**[01:56](https://www.youtube.com/watch?v=5192csoTkVo&t=116s)** a, like, terminal app for your, um, for your phone? And these are also good. The w- the annoying things I find with it is, like, managing SSH keys and setting all that up.

**[02:06](https://www.youtube.com/watch?v=5192csoTkVo&t=126s)** Also, having, uh, touch controls and having it work with your existing workflows that you may have, uh, in something like tmux.

**[02:16](https://www.youtube.com/watch?v=5192csoTkVo&t=136s)** So another question. Tmux users? Got any? Only a, a couple, and that wa- unsure face as well. Okay. So if we don't use tmux, that's fine. So I used to be, I used to be a big VS Code man, and then now I just, maybe 'cause I think it's cool, I use the terminal.

**[02:34](https://www.youtube.com/watch?v=5192csoTkVo&t=154s)** But also, it's nice because it's a portable setup and I can-- I've got a remote dev machine, I can SSH into it. It's got all my same stuff on it.

**[02:41](https://www.youtube.com/watch?v=5192csoTkVo&t=161s)** So before we get onto the mobile bit, I will just show you,

**[02:46](https://www.youtube.com/watch?v=5192csoTkVo&t=166s)** um, tmux. So this is my terminal, and why not have four different coding agents on there at the same time? And so what tmux is, is essentially like a window manager for your terminal, so you're able to have these panes like this, and you're also able to have, um, windows that you can switch between.

**[03:06](https://www.youtube.com/watch?v=5192csoTkVo&t=186s)** You see the tabs along the bottom. But you can also, like, customize it. It's probably a bit hard to read on the screen, but I've got stuff in the bottom that says, oh, this is the CPU usage and all this sort of stuff.

**[03:18](https://www.youtube.com/watch?v=5192csoTkVo&t=198s)** Like, I can press buttons, and then I can see, like, how the computer's going or whatever, CPU, blah, blah, blah. Um, and I can, uh, set up all custom key commands.

**[03:28](https://www.youtube.com/watch?v=5192csoTkVo&t=208s)** So for example, I press this and then how, how agent maxing, how token maxing are you feeling? Do you think you can manage sixteen? Probably not. Four, let's say, and then you just press that, and then it does that.

**[03:41](https://www.youtube.com/watch?v=5192csoTkVo&t=221s)** And I didn't know how to do any of this, and I probably still don't 'cause obviously I vibed it. It knows how to use tmux. So you just have, like, a vision in your head, like, "I wanna be able to do this."

**[03:52](https://www.youtube.com/watch?v=5192csoTkVo&t=232s)** And there are probably o- other cool apps that people use, you know, like Conductor and stuff, and I think it's all great, but at this moment, as Mara said, the, the fuck around and find out stage, I'd rather sort of own what I'm doing and find my own workflows for now.

**[04:05](https://www.youtube.com/watch?v=5192csoTkVo&t=245s)** But we'll see. And so, uh, that's a bit of tmux. But a little bit more of tmux, actually. I'm just-- I should've called my talk Tmux Talk. But, um, so let's say I'm, I, I've done something on Claude Code, and it's done some work, and then I wanna see the diff.

**[04:22](https://www.youtube.com/watch?v=5192csoTkVo&t=262s)** Well, I can, uh, load up lazygit in a, in a window by just pressing some buttons, and then I can scroll through it, and I can see all my Git stuff.

**[04:32](https://www.youtube.com/watch?v=5192csoTkVo&t=272s)** Or th- there's other ones. There's a thing called Critique, and then I can scroll through the diff there 'cause we're checking our code, of course, before, uh, we're committing it.

**[04:40](https://www.youtube.com/watch?v=5192csoTkVo&t=280s)** Um, and other, like, random things is, like, sometimes you have some,

**[04:46](https://www.youtube.com/watch?v=5192csoTkVo&t=286s)** you have some random port being used and you're like, "Why, why isn't my dev server running? Oh, it's, there's agent browser running on here. Let's kill it." And you can do that, and you can create all these little tools and create your own workflow.

**[04:59](https://www.youtube.com/watch?v=5192csoTkVo&t=299s)** Um, and then still not ship anything that users use anyway. But anyway, um, the point is you can customize stuff. So that's that, and then from there,

**[05:12](https://www.youtube.com/watch?v=5192csoTkVo&t=312s)** I've got all my custom workflows that make me incredibly productive, of course. And then I'm like, "Okay,

**[05:19](https://www.youtube.com/watch?v=5192csoTkVo&t=319s)** now I wanna go and ruin my family time." Now I can do that. So here's my, here's my phone, and I can open up here. So it's a progressive web app, so it works on iOS and Android.

**[05:31](https://www.youtube.com/watch?v=5192csoTkVo&t=331s)** And you're-- I'm running a server on my machine. And I press, we've got a Pi version, or we got, this is the machine we were just in. Um, and so that's where we were.

**[05:41](https://www.youtube.com/watch?v=5192csoTkVo&t=341s)** We're exactly there. And it's f- it's, you can, if I scroll back, oh, it doesn't work. It usually shrinks, but it's 'cause I'm switching. Anyway. Um, and so I can do all that same stuff.

**[05:51](https://www.youtube.com/watch?v=5192csoTkVo&t=351s)** So say I need to put it into plan mode or whatever. There's a little Shift + Tab thing here that I can switch it into plan mode. If I wanna load up Git, I've got a little thing for that.

**[06:02](https://www.youtube.com/watch?v=5192csoTkVo&t=362s)** If I wanna o- open up the Critique thing, I can scroll. It's all got the ges- all the gesture stuff. Um, and so if we look at this, it's not winning any design awards, right? [laughs]

**[06:15](https://www.youtube.com/watch?v=5192csoTkVo&t=375s)** It looks like shit. But you can actually ... It's, I'd argue it's, like, it's minimally functional or, or maybe functional. So you can, uh ... I've got, like, a touch ...

**[06:26](https://www.youtube.com/watch?v=5192csoTkVo&t=386s)** So you can, like, double-click, and it will zoom into each pane, and then you can scroll on the panes or whatever, um, as you please. There's nothing to scroll there.

**[06:34](https://www.youtube.com/watch?v=5192csoTkVo&t=394s)** We can scroll on this one. So, you know, I can scroll on there or I can zoom in, zoom out. Um, all that stuff. And so, uh, that's, that's basically it.

**[06:44](https://www.youtube.com/watch?v=5192csoTkVo&t=404s)** So the idea is that you have your workflow. You might like tmux, and if you don't already, you might get into it. And then you can set it up.

**[06:50](https://www.youtube.com/watch?v=5192csoTkVo&t=410s)** And talking of which, so yeah, it's an open source thing. I'll put a QR code, but it's called Remobi. Um, and so, uh, you know what the best idea is, is when you see a command that just runs a random shell script, you copy and you paste that into your terminal because you know it's gonna lead to

**[07:09](https://www.youtube.com/watch?v=5192csoTkVo&t=429s)** good results. And so if you do this, you don't have to do that, it will, it will guide you through and it installs a skill that helps you set up tmux if you haven't got it already.

**[07:17](https://www.youtube.com/watch?v=5192csoTkVo&t=437s)** Or if you've got tmux, it turns it into key bindings that you- for your setup in the little touch screen mode on Remobi, and it just helps you set up.

**[07:26](https://www.youtube.com/watch?v=5192csoTkVo&t=446s)** But you can just install the skill and install the npm package and have fun. Um, and I think that's basically it. So even if you're not gonna do it, give us a few stars, would you, on the old GitHub?

**[07:41](https://www.youtube.com/watch?v=5192csoTkVo&t=461s)** Um, and I think, I think that's it. Um,

**[07:46](https://www.youtube.com/watch?v=5192csoTkVo&t=466s)** thank you very much. [applause]

**[07:52](https://www.youtube.com/watch?v=5192csoTkVo&t=472s)** Can I ask a question?

**[07:53](https://www.youtube.com/watch?v=5192csoTkVo&t=473s)** Yeah, yeah, you can.

**[07:54](https://www.youtube.com/watch?v=5192csoTkVo&t=474s)** Um, how, how do you control tmux remotely? Is it, is that, is that just a feature of tmux? Can I not use-

**[08:02](https://www.youtube.com/watch?v=5192csoTkVo&t=482s)** Uh, yeah, so, uh, yeah, t- uh, tmux is just the thing that makes it all, like, the panes and stuff. Uh, so you're just jumping. So when you set up Remobi, you basically don't even have to think about it.

**[08:12](https://www.youtube.com/watch?v=5192csoTkVo&t=492s)** It just run, it just calls tmux, and then you just, like, log straight into your session. So you don't, you don't really have to do anything. Yeah.

**[08:21](https://www.youtube.com/watch?v=5192csoTkVo&t=501s)** Uh, following up onto his question, what's the communication between the phone and the- Yeah ... It's just a website. I didn't, I didn't touch on this at all, which is very, very key point.

**[08:30](https://www.youtube.com/watch?v=5192csoTkVo&t=510s)** So yeah, it's just, it's just over the internet. But, so I use Tailscale to do it, but you could use Cloudflare Tunnels, ngrok, whatever you like, and yeah. And security is your concern of that thing.

**[08:43](https://www.youtube.com/watch?v=5192csoTkVo&t=523s)** Yeah. If you, if you, if you, if you just put it on the public internet, you've pwned your own computer, so.

**[08:49](https://www.youtube.com/watch?v=5192csoTkVo&t=529s)** Is, is Tailscale the default process of setting that up?

**[08:51](https://www.youtube.com/watch?v=5192csoTkVo&t=531s)** Yes. Yeah, yeah, yeah. Yeah.

**[08:52](https://www.youtube.com/watch?v=5192csoTkVo&t=532s)** 'Cause if not, I'd be a little worried.

**[08:54](https://www.youtube.com/watch?v=5192csoTkVo&t=534s)** Yeah, yeah. Yeah. So, yeah, it's the default thing. Yeah. Yeah, yeah. But,

**[08:59](https://www.youtube.com/watch?v=5192csoTkVo&t=539s)** well, all right. Thank you very much. [applause] [outro jingle]
