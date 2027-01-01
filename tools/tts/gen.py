import json, re, subprocess, numpy as np, soundfile as sf, base64, sys
from kokoro_onnx import Kokoro
k = Kokoro("kokoro.onnx", "voices.bin")
SENT = ["Once upon a time, in a land far, far away, there was a peach who loved to dress up as a pirate.",
        "She had a little sister and best friend, a potato, who loved to dress up as a dragon.",
        "They lived in a beautiful castle on Candy Island, where the sand was sherbet and the rain was sprinkles.",
        "One sunny morning, Peach said, “Let’s go on an adventure!”",
        "“Rawr,” said Potato. That means yes."]
VOICES = [("nicole","Nicole","af_nicole",.9,"en-us"),("n70h","Nicole + a little Heart",{"af_nicole":.7,"af_heart":.3},.85,"en-us"),("n50h","Nicole + Heart, half and half",{"af_nicole":.5,"af_heart":.5},.82,"en-us"),("n50s","Nicole + Sarah, half and half",{"af_nicole":.5,"af_sarah":.5},.82,"en-us"),("n35h","Mostly Heart, a touch of Nicole",{"af_nicole":.35,"af_heart":.65},.78,"en-us")]
def style(v):
    if isinstance(v,str): return v
    return sum(k.get_voice_style(n)*w for n,w in v.items())
def timings(samples, sr, text, lang):
    a = np.abs(samples); win = int(sr*.03)
    env = np.convolve(a, np.ones(win)/win, 'same'); loud = env > env.max()*.035
    on = np.where(loud)[0]; t0, t1 = on[0]/sr, on[-1]/sr
    # silent gaps inside the speech
    gaps=[]; i=on[0]
    while i < on[-1]:
        if not loud[i]:
            j=i
            while j < on[-1] and not loud[j]: j+=1
            if (j-i)/sr > .11: gaps.append((i/sr, j/sr))
            i=j
        else: i+=1
    words = text.split()
    def wt(x):
        core = re.sub(r"[^A-Za-z’']", "", x)
        try: ph = len(k.tokenizer.phonemize(core, lang)) if core else 1
        except Exception: ph = len(core)
        return max(ph,1)+1
    segs=[[]]
    for n,x in enumerate(words):
        segs[-1].append(x)
        if n < len(words)-1 and re.search(r"[,;:.!?]”?$", x): segs.append([])
    nb=len(segs)-1
    if len(gaps) >= nb:
        use = sorted(sorted(gaps, key=lambda g: g[0]-g[1])[:nb])
        bounds=[t0]+[t for g in use for t in g]+[t1]
        spans=[(bounds[2*i], bounds[2*i+1]) for i in range(len(segs))]
    else:
        tot=sum(wt(x) for x in words); spans=[]; t=t0
        for sg in segs:
            d=(t1-t0)*sum(wt(x) for x in sg)/tot; spans.append((t,t+d)); t+=d
    out=[]
    for sg,(a0,a1) in zip(segs,spans):
        tot=sum(wt(x) for x in sg); t=a0
        for x in sg:
            d=(a1-a0)*wt(x)/tot; out.append([round(t,3), round(t+d,3)]); t+=d
    return out
res={}
for vid,name,voice,speed,lang in VOICES:
    clips=[]
    for i,s in enumerate(SENT):
        samples, sr = k.create(s, voice=style(voice), speed=speed, lang=lang)
        sf.write("tmp.wav", samples, sr)
        fn=f"{vid}_{i}.mp3"
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tmp.wav","-ac","1","-b:a","56k",fn],check=True)
        clips.append({"file":fn,"dur":round(len(samples)/sr,3),"words":timings(samples,sr,s,lang)})
    res[vid]={"name":name,"clips":clips}
    print(vid, sum(c["dur"] for c in clips))
json.dump({"sentences":SENT,"voices":res}, open("voices.json","w"), ensure_ascii=False)
