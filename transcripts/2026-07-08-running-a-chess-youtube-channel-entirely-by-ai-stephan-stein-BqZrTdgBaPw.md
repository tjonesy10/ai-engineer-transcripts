---
title: "Running a Chess YouTube Channel entirely by AI — Stephan Steinfurt, TNG"
video_id: "BqZrTdgBaPw"
url: "https://www.youtube.com/watch?v=BqZrTdgBaPw"
upload_date: "2026-07-08"
date_precision: "exact"
duration: "16:31"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2774
---

# Running a Chess YouTube Channel entirely by AI — Stephan Steinfurt, TNG

[Watch on YouTube](https://www.youtube.com/watch?v=BqZrTdgBaPw) · uploaded 2026-07-08 · 16:31 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/BqZrTdgBaPw-running-chess-youtube-channel-entirely-by-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=0s)** [upbeat music] Hello, everyone.

**[00:16](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=16s)** Um, yeah, Swyx wrote a blog post and said, "Okay, don't write boring titles," so I changed my title again actually and said, "Okay, we are wor-- working on the Holy Grail of chess programming."

**[00:26](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=26s)** And if you knew me, I mean, I'm usually not the kind of guy who oversells stuff, so it's actually a quote from someone else, uh, about this. Because, like, roughly a week ago, there was an article on, on one of the biggest newspapers in Germany, which was, um, um, discussed a couple of approaches to, um, yeah, new

**[00:44](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=44s)** approaches to doing, um, yeah, combining AI with chess. And yeah, they had said, um, "It could easily take another five years until AI explains chess as well as a human trainer.

**[00:56](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=56s)** Wilhelm Weber calls it the Holy Grail of chess programming, and work is already underway in Munich." And that's basically where we are from, right? And we showed them a couple of videos, um, that, that my boss has mentioned and myself.

**[01:09](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=69s)** And yeah, they were completely created by our AI engine, and I wanna quickly tell you a little bit how that's, uh, working. So maybe, um, don't wanna only show it to the newspaper, but also show it to you.

**[01:21](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=81s)** There's a two-minute video of what the outcome is. So I'm gonna start it now.

**[01:29](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=89s)** In this position, Black's queen is currently under fire from the white rook on the H file. Trying to find safety, Black slides the queen over to G4. This is a crushing blunder.

**[01:43](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=103s)** It looks like a completely safe square, but moving off the H file allows White to unleash a spectacular mind-bending sacrifice. White plays rook takes H5.

**[01:57](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=117s)** White is offering up a full exchange, but this is a masterful trap built on incredible knight geometry. Let's look at what happens if Black takes the bait. First, if Black simply recaptures with the G pawn taking on H5, White springs the trap.

**[02:16](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=136s)** The knight jumps into the action with knight to F6 with check.

**[02:21](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=141s)** Look at this beautiful octopus knight on F6. It hits the king on G8 while simultaneously skewering that newly placed queen on G4. A lethal fork. The king is forced to step aside to F8, and the knight simply scoops up the queen on G4.

**[02:40](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=160s)** But wait, let's back up. What if Black tries to be clever and avoids the pawn capture? Black could capture the rook with the queen, playing queen takes H5. But it is the exact same trap.

**[02:55](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=175s)** The queen is attracted right into the danger zone. By pulling the queen to H5, White set up the exact same trick and plays knight to F6 check anyway. Once again, the king is attacked, and the knight reaches across the board to attack the queen on H5.

**[03:14](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=194s)** No matter how Black captures the sacrificed rook, the queen gets forked because this knight magically controls both G4 and H5. The king must step aside to F8, and the knight captures the queen on H5.

**[03:30](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=210s)** This is a gorgeous double duty fork demonstrating the terrifying hidden power of the knight. Always watch out for these tricky jumping pieces when your king is exposed.

**[03:42](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=222s)** So actually, when I prepared the talk yesterday, I, um, I wanted to show a different vi- video, but, um, yeah, we are, um, automatically creating these videos every, every night and, and uploading them to YouTube.

**[03:53](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=233s)** And when I this morning had a quick look if there's anything embarrassing there which I could, should hide, hide from all of you, I thought, "Okay, actually, there's this video, and it's actually even better than the other one, so might go for that one."

**[04:06](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=246s)** And, uh, yeah, as I said, it's automatically created. Um, we, um, basically download, um, yeah, chess games from Lichess every, every night and analyze them in the background and then let our agent run and analyze it in more depth.

**[04:20](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=260s)** From that analysis, we then create some special format with, from which we can later on then create a video. And yeah, the video in the end shows variations being explained.

**[04:31](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=271s)** It shows brilliant moves, uh, blunders, and yeah, and it's all, uh, automated.

**[04:37](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=277s)** And, um, yeah, so how does it work? So maybe backing up a little bit, what's the general problem? The problem is we've had really good chess engines for multiple, yeah, decades actually, and but they can't really explain chess well.

**[04:52](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=292s)** On the other hand, we have now LLMs. They can, well, say, um, have words and, uh, describe things, but they can't play chess well. So we have to somehow combine them.

**[05:03](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=303s)** That's the main challenge. And yeah, we have n- now have built an agent which, um, has a lot of tools, which is basically the, um, main, uh, yeah, important ingredient here.

**[05:14](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=314s)** But, um, what is also important is the LLM which we're using under the hood. So Gemini 3.1 Pro, which recently came out, is actually, like, the best model I've seen so far on, on chess.

**[05:26](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=326s)** I'm pretty sure they've did, did some, done some, yeah, yeah, uh, in-depth post-training on the model, and you can really see in the reasoning traces that it really understands chess a lot better than the previous models.

**[05:38](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=338s)** Um, but what we have now put on top of that particular model is a list of tools. So what have you got? Um, we have got a tool for legal moves, um, yeah, to just prevent it from ever, like, thinking about something completely illegal, right, on a chess board, which might un- otherwise happen.

**[05:55](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=355s)** Then we basically give the agent a complete chess board and let it play moves and take them back and, uh, go to various, um, variations itself. It can then always run a chess engine and, um, yeah, also have, get some other kind of chess data, for example, looking at Checks, captures, and threats.

**[06:13](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=373s)** And yeah, for some kind of videos, we also include web search because then might be interesting to also describe the historic context of a game or something like that.

**[06:22](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=382s)** So looking at one particular tool in, in detail, there's the checks, captures, and threats tool. Um, that's actually quite well-known in chess as a like a, like a beginner's explanation, um, of what you should be focusing on if you've got a, um, position.

**[06:37](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=397s)** So this is a relatively complicated position in which, um, I'm guessing not that many people in the audience would immediately know which one is the best move. I mean, does, does anyone wanna have a guess at it?

**[06:48](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=408s)** No, I mean, it's, it's pretty complicated, to be honest. It's a tile game. Um, but what we are giving the, the LLM now in this situation is not only the best move, but we are giving it also access to checks, captures, and threats because it otherwise might, might miss that.

**[07:03](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=423s)** And you can see that there are a couple of check moves, um, yeah, on the left board, um, some of which are obviously wrong. So like for example, with a, a queen taking the bishop on, on A4 is obviously a bad move.

**[07:17](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=437s)** Um, some other queen moves to give a check, they are quite reasonable. But actually, the best move in this whole situation is to sacrifice the rook on E3, which is not completely obvious here, but that's actually the best move.

**[07:30](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=450s)** In other situations, it might be, however, much better to look at the check, uh, of the, at the capture moves. And, um, by providing all this via one tool, we give quite some diversity to the agent to, um, then maybe, maybe later on explore other kinds of, um, variations.

**[07:48](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=468s)** So maybe it wants to check all of these moves and, and, uh, yeah, describe which ones are actually bad because a human might think about them, and it's-- so it's not always about the very, very best move which we have to describe.

**[08:03](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=483s)** Um, in general, the big question is who should do the thinking? So when we started this whole project, we initially had a like, uh, some Python scripts which would analyze a chess position and would then assemble information from various, um, positions and would say, "Okay, here there are the check moves, and that's the engine evaluation."

**[08:22](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=502s)** And then we would then pass it on to the, um, language model to then have a whole description. But what, um, ha- changed last year when reasoning models came out was actually that the, the agents could, um, yeah, rather think themselves about the, the positions, and they were already pretty good.

**[08:42](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=522s)** So, um, the best model which we've been using like in, in autumn last year was Grok 4. Surprisingly, that was sort of the best one. But, um, yeah, also the other models, like from OpenAI and so on, they also, um, have quite some decent, uh, base chess knowledge to be able to then call the tools at the

**[09:01](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=541s)** right position and then, like, assemble all the knowledge. And yeah, as I already mentioned, this kind of conflicting information which we provide via the tools is actually very beneficial.

**[09:11](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=551s)** So, um, we also have, um, other kind of tools which more, more geared towards, um, yeah, having-- getting out the more human moves and positions and, yeah, that also helps to balance the, um, the description of not being too much focused on the best moves, but also like on the most human moves.

**[09:30](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=570s)** Also, in the historical context, there might be, uh, like some valuable information, um, which moves have actually been played, or someone might have described something in, in detail which we might wanna analyze.

**[09:41](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=581s)** So all these kind of things, um, get into the mix in the context.

**[09:46](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=586s)** Yeah, after we did the whole analysis, we would then create it into a special format which we could then easily transfer into a, um, yeah, into a video. Um, we then use ElevenLabs v3 for text-to-speech.

**[10:01](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=601s)** Yeah, it's actually quit- pretty nice that there are now also these audio tags like, uh, you can put this "excited" in there, and it would then sound excited. And yeah, and also the agent also decides by itself which squares it wants to highlight, which arrows want, it wants to draw, and if something should be considered a brilliant

**[10:20](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=620s)** move or not. Yeah, and now maybe also some other questions. So is that all slop which we are, which we are creating? I think not, obviously. Um, but yeah, I mean, we are able to create many, many, many such videos, so we have to really balance of how much do we wanna put out there on YouTube.

**[10:40](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=640s)** So, um, what is the input? I mean, the input is actually human games. So in a, in a sense, um, what we are now positioned at is we could be creating videos of your games, and you could send the videos then to your friends and family.

**[10:54](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=654s)** And, um, we are not trying to, um, I don't know, put in these artificial things like exploding position, uh, like, uh, exploding kings or something like that on check, checkmate which might, might be beneficial for the view count and so on.

**[11:09](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=669s)** But we are really trying to, uh, yeah, get the most out of the chess quality. Uh, in general, why are we doing this? I mean, there are a lot of interesting and great streamers.

**[11:18](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=678s)** So for example, [REDACTED:username] is one, one maybe the, the, uh, yeah, most well-known streamer. But they-- he would probably not, um, describe one of your games or my games, uh, in his videos.

**[11:31](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=691s)** But we now have a, a way to also scale for other people who are not like the best players in the world and who might, which, um, yeah, might also like to have a video.

**[11:41](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=701s)** And yeah, we've got a, a YouTube channel and, um, yeah, currently it's like something like 500k views and, yeah, more than 4,000 subscribers. Most of them actually were, um, yeah, subscribed within the last month, so it's actually going up quite a bit there.

**[11:57](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=717s)** Yeah, and that's it. If you've got any more questions, I mean, ask them or send me a message via these platforms here, whatever. And yeah, that's it. [audience clapping]

**[12:09](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=729s)** Yeah. Uh, how, how... What does, what does it cost? Are you monetizing YouTube? Is it like covering the LLM inference cost yet? Well, currently, we don't make any money yet because we are not-- haven't reached the monetization stage yet, and so it's net minus at the moment.

**[12:25](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=745s)** But okay, it might change. We'll see.

**[12:32](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=752s)** Videos you're generating and how many like the, the quality benefit has there been?

**[12:37](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=757s)** Yeah, I mean, so, um, this whole, uh, automation we only like enabled like a couple of weeks ago, and so currently I'm still like a little bit skeptic. Should I really like just leave it, uh, upload videos?

**[12:50](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=770s)** And yeah, I'm mostly still leaning on, okay, I still wanna watch them first ones. But, um, yeah, the error rate is actually pretty low. So I would say every 20th, um, video maybe has a, a very weird description in which there's, I don't know, a checkmate, uh, and, uh, that's missed or something like that.

**[13:09](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=789s)** But I mean, that's usually also then of, uh, valuable information, right? Because maybe some like one tool call was not done at the very end and okay, we can learn something from that.

**[13:19](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=799s)** But I've actually much more now switched to, okay, I don't care anymore, and even if there's a bad video, then I'll take it down afterwards maybe. Yeah.

**[13:31](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=811s)** Anything else? Yeah.

**[13:33](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=813s)** What is the, what does it cost for the video?

**[13:36](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=816s)** Um, it's, um, something on the order of, yeah, 20, 30 cents, something like that. So I mean, we also have created a couple of other videos which are like, uh, much, much longer, and there it can also get to euros and something like that.

**[13:51](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=831s)** Um, currently we are not trying to optimize the costs too much because, um, uh, we rather want to err, err on having a too good description sort of. And but there are also a couple of optimization possibilities in there, I don't know, redundant tool calls.

**[14:07](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=847s)** Sometimes the agent goes through a game like twice or something like that, and yeah, that's obviously stupid in a sense.

**[14:16](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=856s)** Yeah.

**[14:16](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=856s)** You were talking about, um, human move. Is it like grandmaster human move or like the, you know, uh, human move that you might put in the mix?

**[14:26](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=866s)** Yeah, basically all. I mean, so there's this, this, um, uh, Maia engine, which was also mentioned, uh, uh, yesterday in the talk, so, um, by the University of Toronto, which, um, yeah, they trained a model w- in which you can basically, uh, put a, yeah, rating of, uh, of a player, and then it would roughly, um, give

**[14:47](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=887s)** you, uh, a move which that player might wanna play. But it's not like it... I mean, it's not like perfect in that sense, right? But it still might be valuable information that maybe some move like this, uh, deserves a description.

**[15:01](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=901s)** So we don't necessarily need to have what really a human would be playing of that strength, but rather like a mix of different things to consider.

**[15:10](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=910s)** To explain like someone learning-

**[15:13](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=913s)** Yes, exactly

**[15:13](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=913s)** ... 160 ELO or, you know, something, someone that doesn't play for a while, yes.

**[15:19](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=919s)** Yeah.

**[15:19](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=919s)** You want to explain to-

**[15:21](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=921s)** Yes. I mean, these, these things could also be used then for targeting a little bit more like for the audience, rather have like videos for better players or videos for worse players.

**[15:32](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=932s)** And, um, currently, uh, we are also not really sure exactly how, which videos we should be putting up there or not. I mean, sometimes we also have videos with a checkmate in one, which for like good players is sort of ridiculous.

**[15:45](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=945s)** I mean, you see it, uh, immediately. But on the other hand, there are, there are real beginners who really don't see that and need also an explanation, uh, why that's a checkmate and so on.

**[15:55](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=955s)** So yeah, it's, it's all a bit of a balancing question, which we are not really sure yet. Yeah.

**[16:00](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=960s)** Have you tried other games?

**[16:02](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=962s)** No, not yet. But yeah, I mean, it's sort of, uh, possible to extend in then. Yeah.

**[16:11](https://www.youtube.com/watch?v=BqZrTdgBaPw&t=971s)** Okay. Yeah. Then that's it. Thanks. [clapping] [outro jingle]
