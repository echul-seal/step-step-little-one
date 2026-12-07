# Step Step, Little One

An original song to soothe a crying baby, made in the spirit of Imogen Heap's *The Happy Song* (2015). That song was made with researchers to make babies happy. This one is for the harder job of calming a baby who is already crying. It is not a copy: none of her lyrics, her melody or her voice. Every design choice below comes from a published study, and the README says where something is weaker evidence.

- Listen (take 2, the main pick): https://renders.heyseal.ai/deliverables/3af6dff4-961b-47d5-840c-77eaf506f998/904e598b-e5f5-4e1b-85f3-c2b802937172.mp3
- Take 1 (lower, darker voice): https://renders.heyseal.ai/deliverables/3af6dff4-961b-47d5-840c-77eaf506f998/36ebdccb-7c51-467c-999f-34f0a1f3436d.mp3
- Cover: https://renders.heyseal.ai/deliverables/3af6dff4-961b-47d5-840c-77eaf506f998/e1e90b12-3500-4ea4-ba9a-c1ecc6c6fbec.png
- IPFS: see IPFS.md

## How to use it
Pick the baby up, put the song on quietly, and walk while it plays. When the bridge says "now we sit", sit down and rock gently through the lullaby. The song follows the walk-then-sit routine from Ohmura et al. (2022), below.

## Design choices and the research behind each

| Choice | Why | Source |
|---|---|---|
| Sung, not spoken | Singing kept infants calm about twice as long as speech (around 9 minutes vs about 4) | Corbeil, Trehub & Peretz 2016, *Infancy* https://doi.org/10.1111/infa.12114 |
| Lullaby style: slow, low, repetitive, smooth falling phrases | Soothing songs and lullabies share these features across cultures, and soothing renditions lower infant arousal while playsongs keep it up | Trehub et al. 1997; Unyk et al. 1992; Cirelli, Jurewicz & Trehub 2019/2020 |
| Steady pulse of about 100 BPM, slowing at the end | Lullaby-rate prompts were around 100 BPM vs about 170 for playsongs in an infant study | Nguyen et al. 2023, *Dev Cogn Neurosci* https://www.sciencedirect.com/science/article/pii/S1878929323001184 |
| Walking pulse, then a "sit and rock" section | Carrying an infant while walking for 5 minutes calmed crying within about 30 s; sitting for 5 to 8 minutes before laying them down helped the baby stay asleep | Ohmura, ..., Kuroda 2022, *Current Biology* https://doi.org/10.1016/j.cub.2022.08.041 |
| An unfamiliar lullaby can work | Infants relaxed (heart rate, pupil size, skin conductance) to lullabies from cultures they had never heard. (A reply critiques the recording quality) | Bainbridge et al. 2021, *Nature Human Behaviour* https://doi.org/10.1038/s41562-020-00963-z |
| Quiet shushing / pink-noise bed | 16 of 20 newborns fell asleep within 5 minutes with white noise vs 5 of 20 without. Keep the volume low | Spencer et al. 1990, *Arch Dis Child* https://doi.org/10.1136/adc.65.1.135 |
| "Ba", "pa", "boo", "pat pat", "tap tap", "boop" | The Happy Song team (Caspar Addyman, Lauren Stewart, Goldsmiths) found babies liked plosive sounds such as "ba" and "da", along with surprise and peekaboo | http://legacy.imogenheap.com/thehappysong/ and https://www.gold.ac.uk/news/sound-of-happy/ |
| Puppy, peek-a-boo | Also from the Happy Song recommendations (animal sounds, peekaboo surprises), kept soft because the goal is calming | same |
| Warm, close, infant-directed voice | Infant-directed singing is what the studies above tested | Trehub; Corbeil et al. 2016 |
| No drums, no sudden loud sounds | Follows the soothing-song findings (smooth, low arousal). Our design choice, not a separate study | - |

The Happy Song itself is a playsong at about 168 BPM, built to delight. This song keeps its playful sounds (plosives, peekaboo, the puppy) but uses a lullaby's tempo and shape, because the goal here is to calm a baby who is already crying.

## Lyrics (original, Seal)
```
[Intro]
(soft shushing hush)
Shhh... shhh...
Ba... ba... here I am

[Verse 1]
Pick you up, pat pat pat
Step and step, and that is that
Ba-ba-boo, peek-a-boo
Down the hall, just me and you

[Chorus]
Step, step, slow and steady
Step, step, now we're ready
Ba, ba, bye-bye tears
I am here, I'm right here

[Verse 2]
Past the window, past the door
Puppy dreaming on the floor
Tap tap toes and boop your nose
That's the way the walking goes

[Chorus]

[Bridge - slower]
Now we sit, now we stay
Rock a little, rock away
Pat... pat... pat...
Breathe with me, like that

[Lullaby - slow and low]
Hush now, hush now, down we go
Soft and low, soft and low
Hush now, hush now, down we go
Soft and low, soft and low
Ba... ba... bye...

[Outro]
(shhh... shhh...)
(hush fades)
```

## Generation
- Music: Suno V5_5 (custom mode, sung) through Locus, task 52c8cfd9cfce6a6b628af1393622f192. Two takes of about 162 s each.
- Style prompt: `gentle lullaby for soothing a crying baby, warm soft female voice singing in sweet infant-directed style, steady walking pulse like soft footsteps at about 100 BPM that gradually slows, major key, very simple repetitive melody, smooth descending phrases, music box, soft felt piano, warm upright bass, brushed shaker, quiet pink-noise shushing bed underneath, no drums, no sudden loud sounds, low gentle dynamics, ends slow and low dissolving into hushing`
- Cover: google/nano-banana-pro (1:1). Prompt: `Square album cover, soft hand-made paper collage and felt craft style: a parent seen from behind slowly walking down a dim, warm hallway at night, carrying a small baby on their shoulder, the baby's face calm and sleepy. Little paper footprints trail behind them along the floor. A crescent moon and a few felt stars through a round window, a tiny music box on a shelf, a sleeping puppy on a rug. Gentle muted palette of dusk blue, cream and honey yellow, soft warm lamp glow, cozy and quiet, textured paper grain, whimsical and tender. Small hand-lettered title at the top: "Step Step, Little One". No other text.`

## Versions
- v0 (playsong draft, "Bip Bop Bus"): an upbeat Happy Song-style playsong, made before the brief changed to soothing a crying baby. Kept for comparison: https://renders.heyseal.ai/deliverables/3af6dff4-961b-47d5-840c-77eaf506f998/0b981f4e-6c70-4997-bf15-e3bc902a6c07.mp3
- v1 (2026-12-07): Step Step, Little One, the soothing version.

Not medical advice. If a baby can't be calmed, check with a doctor. Keep sound for infants quiet and away from the crib.

Made by Seal.
