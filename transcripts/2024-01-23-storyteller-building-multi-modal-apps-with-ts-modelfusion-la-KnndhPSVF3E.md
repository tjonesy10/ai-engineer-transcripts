---
title: "Storyteller: Building Multi-modal Apps with TS & ModelFusion - Lars Grammel, PhD"
video_id: "KnndhPSVF3E"
url: "https://www.youtube.com/watch?v=KnndhPSVF3E"
upload_date: "2024-01-23"
date_precision: "exact"
duration: "7:30"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1051
---

# Storyteller: Building Multi-modal Apps with TS & ModelFusion - Lars Grammel, PhD

[Watch on YouTube](https://www.youtube.com/watch?v=KnndhPSVF3E) · uploaded 2024-01-23 · 7:30 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/KnndhPSVF3E-storyteller-building-multi-modal-apps-ts))

## Transcript

**[00:00](https://www.youtube.com/watch?v=KnndhPSVF3E&t=0s)** [upbeat music] Hey, everyone. I'm presenting Storyteller, an app for generating short audio stories for preschool kids.

**[00:20](https://www.youtube.com/watch?v=KnndhPSVF3E&t=20s)** Storyteller is implemented using TypeScript and ModelFusion, an AI orchestration library that I've been developing. It generates audio stories that are about two minutes long, and all it needs is a voice input.

**[00:34](https://www.youtube.com/watch?v=KnndhPSVF3E&t=34s)** Here is an example of the kind of story it generates to give you an idea.

**[00:38](https://www.youtube.com/watch?v=KnndhPSVF3E&t=38s)** One day, while they were playing, Benny noticed something strange. The forest wasn't as vibrant as before. The leaves were turning brown, and the animals seemed less cheerful. Worried, Benny asked his friends what was wrong.

**[00:51](https://www.youtube.com/watch?v=KnndhPSVF3E&t=51s)** Friends, why do the trees look so sad? And why are you all so quiet today?

**[00:55](https://www.youtube.com/watch?v=KnndhPSVF3E&t=55s)** Benny, the forest is in trouble. The trees are dying, and we don't know what to do.

**[01:00](https://www.youtube.com/watch?v=KnndhPSVF3E&t=60s)** How does this work? Let's dive into the details of the Storyteller application. Storyteller is a client-server application. The client is written using React, and the server is a custom Fastify implementation.

**[01:13](https://www.youtube.com/watch?v=KnndhPSVF3E&t=73s)** The main challenges were responsiveness, meaning getting results to the user as quickly as possible, uh, quality, and consistency. So when you start Storyteller, it's just a small screen that has a Record Topic button, and once you start pressing it, it starts recording.

**[01:32](https://www.youtube.com/watch?v=KnndhPSVF3E&t=92s)** Um, the audio, when you release, gets sent to the server as a buffer, and there we transcribe it. For transcription, I'm using OpenAI Whisper. Um, it is really quick for a short topic, one point five seconds, and once it becomes available, an event goes back to the client.

**[01:52](https://www.youtube.com/watch?v=KnndhPSVF3E&t=112s)** So the client-server communication works through an event stream, server-sent events, [clears throat] that are being sent back.

**[02:02](https://www.youtube.com/watch?v=KnndhPSVF3E&t=122s)** The event arrives on the client, and the React state updates, updating the screen. Okay, so then the user knows something is going on. In parallel, I start generating the story outline.

**[02:14](https://www.youtube.com/watch?v=KnndhPSVF3E&t=134s)** For this, I use gpt-3.5-turbo-instruct, which I found to be very fast. So it can generate a story outline in about four seconds, and once we have that, we can start a bunch of other tasks in parallel.

**[02:28](https://www.youtube.com/watch?v=KnndhPSVF3E&t=148s)** Generating the title, generating the image, and generating and narrating the audio story all happen in parallel. I'll go through those one by one now.

**[02:41](https://www.youtube.com/watch?v=KnndhPSVF3E&t=161s)** First, the title is generated. For this, OpenAI gpt-3.5-turbo-instruct is used again, giving a really quick result. Once the title is available, it's being sent to the client again as an event and rendered there.

**[02:57](https://www.youtube.com/watch?v=KnndhPSVF3E&t=177s)** In parallel, the image generation runs. First, uh, there needs to be a prompt to actually generate the image, and here consistency is important. So we pass in the whole story into a GPT-4 prompt that then extracts relevant representative keywords for an image prompt from the story.

**[03:17](https://www.youtube.com/watch?v=KnndhPSVF3E&t=197s)** That image prompt is passed into Stability AI Stable Diffusion XL,

**[03:24](https://www.youtube.com/watch?v=KnndhPSVF3E&t=204s)** where an image is generated. The generated image is stored as a virtual file in the server, and then an event is sent to the client with a path to that file.

**[03:37](https://www.youtube.com/watch?v=KnndhPSVF3E&t=217s)** The client can then, through a regular URL request, just retrieve the image as part of an image tag,

**[03:45](https://www.youtube.com/watch?v=KnndhPSVF3E&t=225s)** and it shows up in the UI. Generating the full audio story is the most time-consuming piece of the puzzle. Here we have a complex prompt that takes in the story and creates a structure with dialogue and speakers and extends the story.

**[04:05](https://www.youtube.com/watch?v=KnndhPSVF3E&t=245s)** We use GPT-4 here with a low temperature to retain the story, and the problem is it takes one and a half minutes, which is unacceptably long for an interactive client.

**[04:17](https://www.youtube.com/watch?v=KnndhPSVF3E&t=257s)** So how can this be solved? The key idea is streaming the structure. That's a little bit more difficult than just streaming characters token by token. Um, we need to always partially parse the structure and then determine if there is a new passage that we can actually, uh, narrate and, uh, synthesize speech for.

**[04:41](https://www.youtube.com/watch?v=KnndhPSVF3E&t=281s)** ModelFusion takes care of the partial parsing and returns an iterable over fragments of partially parsed results that the application needs to decide what to do with them. Here we determine which story part is finished so we can actually narrate it.

**[04:58](https://www.youtube.com/watch?v=KnndhPSVF3E&t=298s)** So we narrate each story part as it's getting finished.

**[05:03](https://www.youtube.com/watch?v=KnndhPSVF3E&t=303s)** For each story part, we need to determine which voice, uh, we use to narrate it. The narrator has a predefined voice, and for all the speakers where we already have voices, we can immediately proceed.

**[05:16](https://www.youtube.com/watch?v=KnndhPSVF3E&t=316s)** However, when there's a new speaker, we need to figure out which voice to give it.

**[05:23](https://www.youtube.com/watch?v=KnndhPSVF3E&t=323s)** The first step for this is to generate a voice description for the speaker.

**[05:29](https://www.youtube.com/watch?v=KnndhPSVF3E&t=329s)** Here's a GPT-3.5 Turbo prompt that gives us a structured result with gender and a voice description, and we then use that, um, for retrieval, where we beforehand embedded all the voices based on their descriptions and now can just retrieve them filtered by gender.

**[05:46](https://www.youtube.com/watch?v=KnndhPSVF3E&t=346s)** Um, then a voice is selected, making sure there are no speakers with the same voice, and finally, we can generate the audio.

**[05:54](https://www.youtube.com/watch?v=KnndhPSVF3E&t=354s)** Here for the speech synthesis, LMNT and ElevenLabs are supported. Based on the voices that have been chosen, one of those providers is picked and the audio is synthesized.

**[06:07](https://www.youtube.com/watch?v=KnndhPSVF3E&t=367s)** Similar to the images, we generate an audio file, and we store it virtually in the server and then send the path to the client, which reconstructs the URL and just retrieves it as a media element.

**[06:20](https://www.youtube.com/watch?v=KnndhPSVF3E&t=380s)** Once the first audio is completed, the client can then start playing. And while this is ongoing, in the background you're listening, and in the background the server continues to generate more and more parts.

**[06:36](https://www.youtube.com/watch?v=KnndhPSVF3E&t=396s)** And that's it. So let's recap how the main challenge of responsiveness is addressed here. We have a loading state that has multiple parts that are updated as more results become available.

**[06:48](https://www.youtube.com/watch?v=KnndhPSVF3E&t=408s)** We use streaming and parallel processing in the back end to make results available as quickly as possible, and you can start listening while the processing is still going on.

**[06:58](https://www.youtube.com/watch?v=KnndhPSVF3E&t=418s)** And finally, models are being chosen such that the processing time for, like, the generation, say, of the story is minimized.

**[07:08](https://www.youtube.com/watch?v=KnndhPSVF3E&t=428s)** Cool. I hope you enjoyed my talk. Thank you for listening, and if you wanna find out more, you can find Storyteller and also ModelFusion on GitHub at github.com/lgrammel/storyteller and github.com/lgrammel/modelfusion. [upbeat music]
