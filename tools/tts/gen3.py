import json, re, subprocess, numpy as np, soundfile as sf
import importlib.util
src=open('gen.py').read()
exec(src[:src.index("SENT = [")]); exec(src[src.index("def timings"):src.index("res={}")])
VOICE = k.get_voice_style("af_nicole")*.5 + k.get_voice_style("af_heart")*.5
C = {
 "p1": "Once upon a time, there was a beautiful peach who loved to dress up as a",
 "p2": "She had a best friend and little sister, a potato, who loved to dress up as a",
 "p3": "They lived together in a beautiful castle made of",
 "m_jelly": "wobbly jelly!", "m_cookies": "crunchy cookies!", "m_marsh": "squishy marshmallows!",
 "p4": "Outside the castle, five gumdrops sat in a row. Pink, yellow, green, blue, and purple.",
 "p5": "Peach and Potato loved to go on adventures. One day, Peach said to Potato, “We should go on an adventure!”",
 "p5b": "So off they went. But Pinch the grumpy crab was sitting on the bridge.",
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
