---
title: "Agents, Access, and the Future of Machine Identity — Nick Nisi (WorkOS) + Lizzie Siegle (Cloudflare)"
video_id: "px2e2OOS2Sk"
url: "https://www.youtube.com/watch?v=px2e2OOS2Sk"
upload_date: "2025-06-30"
date_precision: "exact"
duration: "14:17"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2280
---

# Agents, Access, and the Future of Machine Identity — Nick Nisi (WorkOS) + Lizzie Siegle (Cloudflare)

[Watch on YouTube](https://www.youtube.com/watch?v=px2e2OOS2Sk) · uploaded 2025-06-30 · 14:17 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/px2e2OOS2Sk-agents-access-future-machine-identity))

## Transcript

**[00:00](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=0s)** [upbeat music] Hi[REDACTED:location_address] I'm Lizzie.

**[00:16](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=16s)** I'm a developer advocate at Cloudflare.

**[00:19](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=19s)** And I'm Nick. I'm a developer experience engineer at WorkOS.

**[00:23](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=23s)** Yes. So at Cloudflare[REDACTED:location_address] I make a lot of AI demos[REDACTED:location_address] AI MCP servers. Anyone here also making any of those?

**[00:32](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=32s)** Yes.

**[00:32](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=32s)** Agents? Nice. Of course[REDACTED:location_address] should've guessed[REDACTED:location_address] 'cause conference. So I've been having fun making agents and MCP servers that act on behalf of me. I built an agent to auto vote in the NBA finals for me[REDACTED:location_address] and then I got blocked eventually. [laughs] [laughs]

**[00:49](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=49s)** Uh[REDACTED:location_address] anyways[REDACTED:location_address] I like book tennis courts in San Francisco[REDACTED:location_address] 'cause Lord knows that is hard enough to do already. So I think that's like a great agent use case.

**[00:57](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=57s)** Agent that acts for me[REDACTED:location_address] automates some of the tedious parts of my life[REDACTED:location_address] things that I want to do. However[REDACTED:location_address] that does beg the question[REDACTED:location_address]

**[01:07](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=67s)** how do you control what they're allowed to do?

**[01:10](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=70s)** Yeah. And we're[REDACTED:location_address] we're moving so fast with all of this and having fun getting it to do things. You know[REDACTED:location_address] GitHub MCP is like one of my favorites because I can just like get it going and[REDACTED:location_address] and[REDACTED:location_address] uh[REDACTED:location_address] have it like read reviews for me[REDACTED:location_address] read diffs for me[REDACTED:location_address] and[REDACTED:location_address] and[REDACTED:location_address] uh[REDACTED:location_address] just help me manage GitHub[REDACTED:location_address] uh[REDACTED:location_address]

**[01:25](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=85s)** which is really awesome. But it's very like developer centric. Obviously[REDACTED:location_address] it's GitHub[REDACTED:location_address] but MCPs in general[REDACTED:location_address] like you have to go and edit this like JSON file and do that[REDACTED:location_address] and it's really tough to[REDACTED:location_address] to like...

**[01:35](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=95s)** I have to give it a PAT[REDACTED:location_address] and[REDACTED:location_address] you know[REDACTED:location_address] that's[REDACTED:location_address] that's an advanced use case for non-developers. Uh[REDACTED:location_address] and so we really need a way to let these tools act on our behalf[REDACTED:location_address] uh[REDACTED:location_address] but in a more traditional way that's easy for[REDACTED:location_address] for end users to be able to set that up.

**[01:52](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=112s)** And[REDACTED:location_address] um[REDACTED:location_address] so yeah[REDACTED:location_address] that-that's what we do at WorkOS. Uh[REDACTED:location_address] we[REDACTED:location_address] we do like authorization and user management[REDACTED:location_address] and like the[REDACTED:location_address] the main point of this talk is to really help[REDACTED:location_address] uh[REDACTED:location_address] drive the idea that we need like the same kind of credentials and[REDACTED:location_address] uh[REDACTED:location_address] authorization that we do with user-facing projects.

**[02:09](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=129s)** We need the agents to do that as well as a start[REDACTED:location_address] and then we have a lot of places that we can go with this as we get more fine-grained.

**[02:16](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=136s)** Um[REDACTED:location_address] but really the[REDACTED:location_address] the point is that OAuth really just isn't for humans anymore. It's for our agents acting on our behalf.

**[02:26](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=146s)** And you know what else agents need? Memory[REDACTED:location_address] persistent storage.

**[02:31](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=151s)** Anyone here use Cloudflare? You think you know what Cloudflare does?

**[02:37](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=157s)** No.

**[02:37](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=157s)** I'm here to tell you that you do not. [laughs] [laughs]

**[02:40](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=160s)** Uh[REDACTED:location_address] [laughs] people are like[REDACTED:location_address] "Oh[REDACTED:location_address] you do security[REDACTED:location_address] CDN[REDACTED:location_address] DDoS protection[REDACTED:location_address] bot management." We do so much more. We have compute[REDACTED:location_address] Cloudflare Workers. We can host your code on the edge.

**[02:51](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=171s)** Uh[REDACTED:location_address] we host AI models you can run inference on. Uh[REDACTED:location_address] Vectorize[REDACTED:location_address] we have a vector database[REDACTED:location_address] a SQL database[REDACTED:location_address] Durable Objects[REDACTED:location_address] which is what we use in our agents framework to maintain memory[REDACTED:location_address] very important.

**[03:05](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=185s)** And video streaming[REDACTED:location_address] image optimization[REDACTED:location_address] so much more. If you use Cloudflare Workers[REDACTED:location_address] we have bindings[REDACTED:location_address] bindings that you interact from your web app[REDACTED:location_address] from your website[REDACTED:location_address] from your agent as well[REDACTED:location_address] because our agents and MCP servers are kind of similar i-in that you can use bindings to interact with other Cloudflare products.

**[03:26](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=206s)** And also just like[REDACTED:location_address] [smacks lips] of course[REDACTED:location_address] you can use other companies' products as well. And of course[REDACTED:location_address] now we have a free tier. Durable Objects used to not be free. [smacks lips]

**[03:35](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=215s)** Now you can use it. And I know startups who use Cloudflare who do not pay us[REDACTED:location_address] and they make money. [laughs] But I digress.

**[03:42](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=222s)** But yeah[REDACTED:location_address] all of these pieces[REDACTED:location_address] they really help to[REDACTED:location_address] um[REDACTED:location_address] like they just fit naturally-

**[03:47](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=227s)** Yeah

**[03:47](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=227s)** ... into building these agents 'cause they'll deliver the code to where you're at[REDACTED:location_address] uh[REDACTED:location_address] and you can use the Durable Objects to store persistence on them. Uh[REDACTED:location_address] and you can also use things[REDACTED:location_address] uh[REDACTED:location_address] like[REDACTED:location_address] like authorization to[REDACTED:location_address] um[REDACTED:location_address] make sure...

**[03:59](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=239s)** And there's a whole OAuth framework with-

**[04:01](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=241s)** Mm-hmm

**[04:01](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=241s)** ... uh[REDACTED:location_address] Cloudflare's[REDACTED:location_address] uh[REDACTED:location_address] agents framework that lets you set up that authorization so that you can easily[REDACTED:location_address] uh[REDACTED:location_address] know who the worker is or the[REDACTED:location_address] uh[REDACTED:location_address] agent is acting on behalf of.

**[04:12](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=252s)** Mm-hmm.

**[04:16](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=256s)** So-

**[04:17](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=257s)** And this agenda will be made available at the end-

**[04:20](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=260s)** Yeah

**[04:20](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=260s)** ... in the GitHub repo. It's a Markdown file.

**[04:24](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=264s)** So we[REDACTED:location_address] we did build[REDACTED:location_address] uh[REDACTED:location_address] an MCP server[REDACTED:location_address] uh[REDACTED:location_address] using Cloudflare and using WorkOS and[REDACTED:location_address] uh[REDACTED:location_address] it's[REDACTED:location_address] it's just a very basic one. You'll be able to check it out[REDACTED:location_address] and you can use it and run it today[REDACTED:location_address] uh[REDACTED:location_address] which is really awesome.

**[04:35](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=275s)** Um[REDACTED:location_address] and we're[REDACTED:location_address] we're just gonna deploy it real quick. So I'll just do[REDACTED:location_address] um[REDACTED:location_address] npm run[REDACTED:location_address] uh[REDACTED:location_address] deploy[REDACTED:location_address] which will run Wrangler to deploy that. And as soon as it's out there[REDACTED:location_address] uh[REDACTED:location_address] we'll be able to see it in my[REDACTED:location_address] uh[REDACTED:location_address] in my compute here.

**[04:52](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=292s)** Oops[REDACTED:location_address] it was just there.

**[04:53](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=293s)** That's the Cloudflare dashboard[REDACTED:location_address] and it's also very easy to run locally as well

**[04:58](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=298s)** with like npm run or Wrangler run[REDACTED:location_address] something similar.

**[05:02](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=302s)** So a few seconds ago[REDACTED:location_address] uh[REDACTED:location_address] we've got it deployed. And going back to the terminal[REDACTED:location_address] it gave me a URL here. And so I can just copy my workers URL[REDACTED:location_address] and I'm gonna go over to my client[REDACTED:location_address] Claude[REDACTED:location_address] and I'm just gonna hit this button and say Add Integration.

**[05:19](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=319s)** And it's gonna pop up. I'll make this big. Uh[REDACTED:location_address] and I can go Add Integration[REDACTED:location_address] and I'll just say I wanna add mcp.shop.

**[05:26](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=326s)** Oh-ho-ho[REDACTED:location_address] what could it be? [laughs] Naming things is hard.

**[05:30](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=330s)** I'm just tacking on slash MCP onto there[REDACTED:location_address] and now I've got mcp-shop[REDACTED:location_address] and I'm gonna connect. And so once I connect[REDACTED:location_address] uh[REDACTED:location_address] this is pulling up and allowing me to tell the agent[REDACTED:location_address] uh[REDACTED:location_address] who to act on behalf of[REDACTED:location_address] me in this case.

**[05:45](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=345s)** Uh[REDACTED:location_address] so I'm gonna sign in with GitHub. It's going to

**[05:50](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=350s)** do its thing[REDACTED:location_address] and then Cloudfl-- Or[REDACTED:location_address] uh[REDACTED:location_address] sorry[REDACTED:location_address] Claude is refreshed[REDACTED:location_address] and now it can act on behalf of me.

**[05:56](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=356s)** And can we see the tools?

**[05:58](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=358s)** Yeah.

**[05:59](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=359s)** Yeah. So what should we ask?

**[06:07](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=367s)** I guess let's order a shirt.

**[06:08](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=368s)** Let's order a shirt. [laughs] I love shirts.

**[06:13](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=373s)** Yo[REDACTED:location_address] I hear I can get a shirt. Get a shirt from you.

**[06:22](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=382s)** Live demos in an LLM. [laughs]

**[06:25](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=385s)** Wi-Fi[REDACTED:location_address] don't fail us. [laughs]

**[06:29](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=389s)** So it's running[REDACTED:location_address] and it recognized that it has tools available now from mcp.shop[REDACTED:location_address] so it's going to list the inventory. We'll go ahead and let it run.

**[06:42](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=402s)** Yeah[REDACTED:location_address] there's an MCP shirt. You can get it for free. Uh[REDACTED:location_address] and you can pick your size[REDACTED:location_address] and then all it needs is just your company name and your mailing address.

**[06:51](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=411s)** And so I'll say gimme. Uh[REDACTED:location_address] I'll say XL and [REDACTED:location_address][REDACTED:location_address] uh[REDACTED:location_address] Bellevue[REDACTED:location_address] Nebraska. There's a Bellevue[REDACTED:location_address] Nebraska.

**[07:04](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=424s)** Huh.

**[07:04](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=424s)** Uh[REDACTED:location_address] and we'll do that. Oh[REDACTED:location_address] it needs my company name.

**[07:15](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=435s)** That's so LinkedIn.

**[07:17](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=437s)** WorkOS duh. Might be my company name is WorkOS duh now. [laughs] [laughs]

**[07:26](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=446s)** So let that run. Oh[REDACTED:location_address] it's sure thinking about it. It's confirmed it.

**[07:41](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=461s)** Done[REDACTED:location_address] and there's my order number. It's gonna be sent to that address[REDACTED:location_address] and I'm gonna say[REDACTED:location_address] ooh[REDACTED:location_address]

**[07:47](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=467s)** what[REDACTED:location_address] uh[REDACTED:location_address] is the order info? So I can see what... Uh[REDACTED:location_address] is[REDACTED:location_address] is my name or my company name WorkOS duh?

**[07:57](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=477s)** Kind of hope it is.

**[07:58](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=478s)** Human in the loop. [laughs] Need to confirm.

**[08:02](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=482s)** No[REDACTED:location_address] it got it.

**[08:03](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=483s)** Ah.

**[08:03](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=483s)** All right. That was totally me[REDACTED:location_address] not Claude. [laughs]

**[08:09](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=489s)** Uh[REDACTED:location_address] so yeah. I was able to order a shirt[REDACTED:location_address] and you can as well[REDACTED:location_address] but that's just a piece of it. So when we ran this[REDACTED:location_address] um[REDACTED:location_address] it's going into...

**[08:19](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=499s)** Close that. Uh[REDACTED:location_address] if we go into my Cloudflare platform here and go to storage KV[REDACTED:location_address] I've got an orders here.

**[08:28](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=508s)** This is key value storage.

**[08:29](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=509s)** Yep. And there is the data from the order. So now I've got that saved off. I can use that[REDACTED:location_address] uh[REDACTED:location_address] and it was all through that interface. So we really just[REDACTED:location_address] like[REDACTED:location_address] gave Claude the tools that it needed[REDACTED:location_address] and it was able to act on my behalf.

**[08:46](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=526s)** And I can go back in and I can say[REDACTED:location_address] like[REDACTED:location_address] "Can you tell me what you

**[08:53](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=533s)** know about me?" And this... [laughs] So[REDACTED:location_address] uh[REDACTED:location_address] we've got a get user info[REDACTED:location_address] and this is really just gonna give me[REDACTED:location_address] like[REDACTED:location_address] mostly the[REDACTED:location_address] the JWT information. What's on my[REDACTED:location_address] my JWT[REDACTED:location_address] uh[REDACTED:location_address] that Claude now knows about me.

**[09:11](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=551s)** So it knows my name[REDACTED:location_address] it knows my email address. In my JWT[REDACTED:location_address] I have my favorite song in there[REDACTED:location_address] um-

**[09:16](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=556s)** Careless Whisper

**[09:18](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=558s)** ... uh[REDACTED:location_address] now I will give you a rendition. Uh [laughs] and so[REDACTED:location_address] um[REDACTED:location_address] from there it also knows that I have admin permissions. Uh[REDACTED:location_address] so I've shod admin access because that's in my roles and permissions.

**[09:32](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=572s)** The[REDACTED:location_address] the other cool thing that you can do[REDACTED:location_address] uh[REDACTED:location_address] with[REDACTED:location_address] like[REDACTED:location_address] the Cloudflare piece of it[REDACTED:location_address] and because[REDACTED:location_address] like[REDACTED:location_address] your[REDACTED:location_address] your MCP server is a[REDACTED:location_address] um[REDACTED:location_address] durable object[REDACTED:location_address] you can also store data[REDACTED:location_address] like[REDACTED:location_address] directly on that that's[REDACTED:location_address] that's located on that.

**[09:46](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=586s)** You wanna explain that?

**[09:48](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=588s)** Durable Objects[REDACTED:location_address] tough name. If you search Twitter[REDACTED:location_address] people tweet about how they're like[REDACTED:location_address] "This is a bad name. Change the name." [laughs] But very fast storage. You can spin them up per user.

**[09:59](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=599s)** Uh[REDACTED:location_address] they're close to the user as well for[REDACTED:location_address] like[REDACTED:location_address] faster retrieval and storage.

**[10:07](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=607s)** And so what I did is I just asked it to change the demo mode to band[REDACTED:location_address] and that ran a tool[REDACTED:location_address] uh[REDACTED:location_address] in the MCP server itself

**[10:16](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=616s)** that is[REDACTED:location_address] uh[REDACTED:location_address] just going in[REDACTED:location_address] and on the[REDACTED:location_address] uh[REDACTED:location_address] context that's associated with this worker object[REDACTED:location_address] it's just changing the mode to band. And so now I've got that[REDACTED:location_address] and now I can say[REDACTED:location_address] um[REDACTED:location_address] "I want another shirt[REDACTED:location_address] please."

**[10:33](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=633s)** And it's gonna try and run it. I'll just always allow that now. [laughs]

**[10:41](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=641s)** And it was able to check that[REDACTED:location_address] and it said[REDACTED:location_address] "Absolutely not. Go away." [laughs]

**[10:46](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=646s)** Wave.

**[10:48](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=648s)** Um[REDACTED:location_address] and so[REDACTED:location_address] like[REDACTED:location_address] we can mix what it knows about me with what it has stored about me on the durable object[REDACTED:location_address] and that's in- unique for every user of it.

**[10:58](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=658s)** And then[REDACTED:location_address] uh[REDACTED:location_address] I can do things like[REDACTED:location_address] uh[REDACTED:location_address] change it again. So if I say pretty please[REDACTED:location_address] it might have a pretty please tool[REDACTED:location_address] uh[REDACTED:location_address] available. [laughs]

**[11:24](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=684s)** Sure is thinking. Yay. Since I asked nicely[REDACTED:location_address] it's gonna let me. [laughs] And I just ordered another shirt.

**[11:31](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=691s)** Prompt engineering. [laughs] If you want to build your own MCP servers on Cloudflare[REDACTED:location_address] you can click to deploy your own with no authorization[REDACTED:location_address] so it's authless. So probably don't do that[REDACTED:location_address] but it is very qui- quick to do so.

**[11:48](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=708s)** You click click to deploy. It generates a GitHub repo for you. You Git clone that[REDACTED:location_address] and then you edit your own tools[REDACTED:location_address] and they give you some tools to begin with[REDACTED:location_address] so it's[REDACTED:location_address] like[REDACTED:location_address] very fast.

**[12:00](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=720s)** But again[REDACTED:location_address] that is authless. Do do auth. And it's still quick to deploy as well with Auth[REDACTED:location_address] just like slightly less fast.

**[12:09](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=729s)** Yeah. And the[REDACTED:location_address] the beauty of this is that we're bringing the[REDACTED:location_address] like[REDACTED:location_address] you know[REDACTED:location_address] pretty simple tools. Like[REDACTED:location_address] this is just an OAuth flow being added to an MCP[REDACTED:location_address] and MCP is effectively just an API.

**[12:20](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=740s)** Uh[REDACTED:location_address] so we're just[REDACTED:location_address] like[REDACTED:location_address] you know[REDACTED:location_address] getting it caught up with the tools that we already have[REDACTED:location_address] uh[REDACTED:location_address] for humans[REDACTED:location_address] but it's important to get this[REDACTED:location_address] uh[REDACTED:location_address] ready to go for these tools to act on our behalf as well.

**[12:31](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=751s)** And where we can see this going in the future is[REDACTED:location_address] like[REDACTED:location_address] much more fine-grained authorization[REDACTED:location_address] where it's maybe[REDACTED:location_address] like[REDACTED:location_address] authorizing[REDACTED:location_address] you know[REDACTED:location_address] per line changes or[REDACTED:location_address] or per tool changes or even[REDACTED:location_address] like[REDACTED:location_address] maybe[REDACTED:location_address] like[REDACTED:location_address] authorizing[REDACTED:location_address] like[REDACTED:location_address] the networks[REDACTED:location_address] uh[REDACTED:location_address] the connections between things[REDACTED:location_address] and just doing...

**[12:46](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=766s)** A- as we see it growing to doing thousands of i- of tasks on our behalf[REDACTED:location_address] this Auth piece is gonna be very important[REDACTED:location_address] uh[REDACTED:location_address] and especially the audit trail as well[REDACTED:location_address] and we can get that with[REDACTED:location_address] with Auth tools too[REDACTED:location_address] just to make sure that[REDACTED:location_address] like[REDACTED:location_address] we can see why this interacted this way[REDACTED:location_address] on whose behalf was

**[13:04](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=784s)** it on[REDACTED:location_address] and what was the end result? Where did it fail? Uh[REDACTED:location_address] where did it go wrong? Things like that.

**[13:09](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=789s)** Think of your users not as users but as deputies. They have access to tools[REDACTED:location_address] and they can use and also misuse them as well. Sometimes I think I trust people.

**[13:19](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=799s)** Like[REDACTED:location_address] I do a live demo[REDACTED:location_address] and I'm like[REDACTED:location_address] "Let's see user[REDACTED:location_address] um[REDACTED:location_address] input." [laughs] People sometimes do not nice inputs. Yeah.

**[13:28](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=808s)** Yeah. So get out there and deputize your own tools. Um[REDACTED:location_address] we'll- we have this repo available. There is the code[REDACTED:location_address] uh[REDACTED:location_address] a QR code for this repo. Also[REDACTED:location_address] the top QR code is to get-

**[13:40](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=820s)** Get your own shirt.

**[13:41](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=821s)** A shirt.

**[13:41](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=821s)** Sorry.

**[13:41](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=821s)** Yeah. Uh[REDACTED:location_address] so or you can just go to mcp.shop[REDACTED:location_address] uh[REDACTED:location_address] which you will run the same workflow that I just ran. Uh[REDACTED:location_address] it doesn't have the Pretty Please tool in it[REDACTED:location_address] though[REDACTED:location_address] uh[REDACTED:location_address] unfortunately.

**[13:50](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=830s)** It'll just[REDACTED:location_address] it'll just do it even if you're mean to it. Uh[REDACTED:location_address] but you can order a shirt for the low[REDACTED:location_address] low price of zero dollars. So go check it out and get an MCPT shirt.

**[14:00](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=840s)** And if you wanna add your own Pretty Please tool[REDACTED:location_address] check out the code in the second QR code[REDACTED:location_address] and we can't wait to see what MCP servers you build with Auth.

**[14:08](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=848s)** Thank you.

**[14:09](https://www.youtube.com/watch?v=px2e2OOS2Sk&t=849s)** Thank you. [audience applauds] [outro music]
