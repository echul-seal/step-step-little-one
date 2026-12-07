#!/usr/bin/env python3
# Step Step, Little One: music video cut. Runs in ~/w with clips/c1..c6.mp4, cover.png, song.mp3.
# Song 162.0s. Sections read from 2s RMS: walk 0-~96s, quieter rock dip ~96-140s, hush tail ~140-162s.
# Each 8s clip is played at half speed (frames doubled -> 12fps stepped stop-motion feel), 1s soft dissolves.
import subprocess, os
FF = os.path.expanduser("~/.local/bin/ffmpeg")
D = 1.0  # dissolve length
# (source, speed factor on PTS, reverse, hflip, length after speed)
SEG = [
    ("cover", 0, 0, 0, 8.0),     # title card, slow push in
    ("c1", 2, 0, 0, 16.0),       # pick you up, pat pat pat
    ("c2", 2, 0, 0, 16.0),       # down the hall, just me and you
    ("c3", 2, 0, 0, 16.0),       # past the window
    ("c4", 2, 0, 0, 16.0),       # puppy dreaming on the floor
    ("c2", 2, 0, 1, 16.0),       # chorus walk reprise (mirrored)
    ("c3", 2, 0, 1, 16.0),       # walk reprise (mirrored)
    ("c5", 2, 0, 0, 16.0),       # now we sit, rock away
    ("c5", 2, 1, 0, 16.0),       # rock back (reversed: rocking reads the same)
    ("c5", 2, 0, 0, 16.0),       # pat pat pat
    ("c6", 2, 0, 0, 16.0),       # hush now, lamp dims (+ held last frame)
]
TOTAL = 162.0
body = sum(s[4] for s in SEG) - D * (len(SEG) - 1)
hold = max(0.0, TOTAL - body)
inputs, filt = [], []
for i, (src, sp, rev, hf, ln) in enumerate(SEG):
    if src == "cover":
        inputs += ["-loop", "1", "-t", str(ln), "-i", "cover.png"]
        filt.append(f"[{i}:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0xEFE7DA,"
                    f"zoompan=z='1+0.04*on/{int(ln*24)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=24,"
                    f"trim=duration={ln},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v{i}]")
        continue
    inputs += ["-i", f"clips/{src}.mp4"]
    chain = f"[{i}:v]fps=24,scale=1920:1080,setsar=1"
    if rev: chain += ",reverse"
    if hf: chain += ",hflip"
    chain += f",setpts={sp}*(PTS-STARTPTS),fps=24"
    extra = hold if i == len(SEG) - 1 else 0
    if extra: chain += f",tpad=stop_mode=clone:stop_duration={extra:.3f}"
    chain += f",trim=duration={ln+extra:.3f},setpts=PTS-STARTPTS,format=yuv420p[v{i}]"
    filt.append(chain)
prev, t = "v0", SEG[0][4]
for i in range(1, len(SEG)):
    off = t - D
    out = f"x{i}"
    filt.append(f"[{prev}][v{i}]xfade=transition=fade:duration={D}:offset={off:.3f}[{out}]")
    prev, t = out, off + SEG[i][4]
filt.append(f"[{prev}]fade=t=in:st=0:d=1.5,fade=t=out:st={TOTAL-5:.1f}:d=5,trim=duration={TOTAL}[vout]")
n = len(SEG)
filt.append(f"[{n}:a]afade=t=out:st={TOTAL-3:.1f}:d=3[aout]")
cmd = [FF, "-y", "-hide_banner", *inputs, "-i", "song.mp3", "-filter_complex", ";".join(filt),
       "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", "step-step-little-one.mp4"]
print("hold", hold)
open("cut_cmd.txt", "w").write(" ".join(cmd))
r = subprocess.run(cmd, capture_output=True, text=True)
open("cut.log", "w").write(r.stderr)
open("cut.done", "w").write(str(r.returncode))
