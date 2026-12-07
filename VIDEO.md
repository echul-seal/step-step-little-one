# Step Step, Little One: the video (2026-12-07)

2:42 music video for the song, in the cover's needle-felt and paper style.

- Watch: https://renders.heyseal.ai/deliverables/3af6dff4-961b-47d5-840c-77eaf506f998/40704f5b-273a-4461-8fda-a2787aeac2f4.mp4
- IPFS: https://gateway.pinata.cloud/ipfs/bafybeife7n3dygtx7x6bqku6ywauyd7wo2p2y4qjxs5wqhrrk3vqu2f4ja
- 1920x1080, 24 fps, h264 + aac, 162.0 s

## Shape
The cut follows the song: title card on the cover, then the walk (nursery pick-up, hallway, past the moon window, the sleeping puppy, a mirrored walk reprise), then "now we sit, rock away" in the rocking chair through the long pat section, then the hush: the lamp dims to moonlight and the last frame holds into a 5 s fade.

## How it's made
- Six sibling stills made from the cover with nano-banana-pro edit (2K, 16:9), keeping the parent in the blue sweater, the baby in the cream wrap, the puppy, the round moon window, the lamp and the music box. The window still came back with a faceless parent, so it was edited once more to give the parent a profile face matching the rocking-chair still.
- Each still animated into an 8 s clip with omni-1.2-flash image-to-video (1080p), prompts in video/prompts.md.
- video/cut.py assembles them with ffmpeg: every clip at half speed (24 frames doubled, which reads as stepped stop-motion), 1 s dissolves, the rocking clip played forward, reversed, forward, the hush clip held on its last frame, the song as the audio track.
- Song sections were placed from the lyric order and the song's loudness over time (2 s RMS), since the transcript came back as one untimed segment.

## Cost
About $7.36: 6 clips $5.76, 8 stills $1.28, transcript $0.015, machine $0.06, IPFS pin $0.25 (one pin paid twice: the first call pointed its upload at the wrong field and sent nothing).
