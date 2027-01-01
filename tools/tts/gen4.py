import json, re, subprocess, numpy as np, soundfile as sf
import importlib.util
src=open('gen.py').read()
exec(src[:src.index("SENT = [")]); exec(src[src.index("def timings"):src.index("res={}")])
VOICE = k.get_voice_style("af_nicole")*.5 + k.get_voice_style("af_heart")*.5
C = {
 "p5": "One day, Peach said to Potato, “We should go on an adventure!”",
 "p5c": "So off they went, all the way to Candy Island.",
 "p4": "On Candy Island, five gumdrops sat in a row. Pink, yellow, green, blue, and purple.",
 "p5b": "But Pinch the grumpy crab was standing on the bridge.",
 "p6": "“Nobody crosses my bridge!” said Pinch.",
 "rp1": "Pinch spun around to look. And around. And around.", "rp2": "He got so dizzy that he fell on his bottom.",
 "rq1": "Peach blew her royal trumpet.", "rq2": "It was so loud that Pinch jumped right up in the air.", "rq3": "“Yes, Your Princess-ness!” he squeaked.",
 "rf1": "Peach waved her magic wand.", "rf2": "Oops! Wrong spell. Now everybody is floating. Even Pinch. Even Pinch’s bottom.",
 "rd1": "Potato took a big breath and roared.", "rd2": "A tiny heart of smoke popped out. Pinch thought it was the cutest thing ever.",
 "rb1": "Potato buzzed round and round his head.", "rb2": "Pinch watched until his eyes went swirly. Then he sat down.",
 "rc1": "Potato made a seaweed and sprinkle sandwich.", "rc2": "Pinch took one bite.", "rc3": "He loved it! He ate the whole thing.",
 "rk1": "They pulled. And pulled.", "rk2": "Off it came! Pinch did a happy wiggle dance.",
 "end": "Then they all crossed the bridge together. The end, for now!",
}
out={}
for cid,text in C.items():
    tts = text + "..." if cid in ("p1","p2","p3") else text
    samples, sr = k.create(tts, voice=VOICE, speed=.82, lang="en-us")
    sf.write("tmp.wav", samples, sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tmp.wav","-ac","1","-b:a","56k",f"story/{cid}.mp3"],check=True)
    out[cid]={"text":text,"dur":round(len(samples)/sr,3),"words":timings(samples,sr,text,"en-us")}
old=json.load(open("story/clips.json")); old.update(out); out=old
for x in ("p5",): pass
json.dump(out, open("story/clips.json","w"), ensure_ascii=False)
print(len(out), sum(v["dur"] for v in out.values()))
