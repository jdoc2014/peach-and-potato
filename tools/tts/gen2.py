import json, re, subprocess, numpy as np, soundfile as sf
import importlib.util
src=open('gen.py').read()
exec(src[:src.index("SENT = [")]); exec(src[src.index("def timings"):src.index("res={}")])
VOICE = k.get_voice_style("af_nicole")*.5 + k.get_voice_style("af_heart")*.5
C = {
 "p1": "Once upon a time, in a land far, far away, there was a peach who loved to dress up as a",
 "p2": "She had a little sister and best friend, a potato, who loved to dress up as a",
 "c_pirate": "pirate!", "c_princess": "princess!", "c_fairy": "fairy!", "c_dragon": "dragon!", "c_bee": "bumblebee!", "c_chef": "chef!",
 "p3": "They lived on Candy Island, where the sand was sherbet and the rain was sprinkles.",
 "p4": "Five gumdrops sat in a row. Pink, yellow, green, blue, and purple.",
 "p5": "One sunny morning, they set out on an adventure. But Pinch the grumpy crab was sitting on the bridge.",
 "p6": "“Snip snap!” said Pinch. “Nobody crosses my bridge!”",
 "p7": "So Peach and Potato decided to",
 "i_pirate": "shout, “Look! Treasure!”", "i_princess": "blow the royal trumpet.", "i_fairy": "wave the magic wand.",
 "i_dragon": "do a dragon roar.", "i_bee": "buzz in circles.", "i_chef": "make a sandwich.", "i_kind": "pull the toffee off his claw.",
 "r_pirate": "Pinch spun around to look. And around. And around. He got so dizzy that he fell on his bottom. Bonk!",
 "r_princess": "Toot! It was so loud that Pinch jumped right up in the air. “Yes, Your Princess-ness!” he squeaked.",
 "r_fairy": "Oops! Wrong spell. Now everybody is floating. Even Pinch. Even Pinch’s bottom.",
 "r_dragon": "Potato roared. It came out as “rawr.” A tiny heart of smoke popped out. “Awwww,” said Pinch.",
 "r_bee": "Bzzzzz! Round and round went Potato. Pinch watched until his eyes went swirly. Plop. He sat down.",
 "r_chef": "It was a seaweed and sprinkle sandwich. Pinch took one bite. “Mmm. Yuck. Mmm!” He ate the whole thing.",
 "r_kind": "They pulled. And pulled. Pop! Off it came. Pinch did a happy wiggle dance. “Snip snap hooray!”",
 "end": "Then they all crossed the bridge together. The end, for now!",
}
out={}
for cid,text in C.items():
    tts = text + "..." if cid in ("p1","p2","p7") else text
    samples, sr = k.create(tts, voice=VOICE, speed=.82, lang="en-us")
    sf.write("tmp.wav", samples, sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tmp.wav","-ac","1","-b:a","56k",f"story/{cid}.mp3"],check=True)
    out[cid]={"text":text,"dur":round(len(samples)/sr,3),"words":timings(samples,sr,text,"en-us")}
for cid,text,rate in (("hi","Hi!",1.45),("bye","Bye bye!",1.45)):
    samples, sr = k.create(text, voice="af_bella", speed=1.0, lang="en-us"); sf.write("tmp.wav", samples, sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tmp.wav","-af",f"asetrate={int(sr*rate)},aresample={sr}","-ac","1","-b:a","56k",f"story/{cid}.mp3"],check=True)
json.dump(out, open("story/clips.json","w"), ensure_ascii=False)
print(len(out), sum(v["dur"] for v in out.values()))
