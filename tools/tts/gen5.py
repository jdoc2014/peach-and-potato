import json, re, subprocess, numpy as np, soundfile as sf
src=open('gen.py').read()
exec(src[:src.index("SENT = [")]); exec(src[src.index("def timings"):src.index("res={}")])
VOICE = k.get_voice_style("af_nicole")*.5 + k.get_voice_style("af_heart")*.5
C = {
 "go": "They loved to go on adventures. One day, Peach said to Potato, “We should go to",
 "d_candy": "Candy Island!", "d_moon": "the Moon!", "d_sea": "under the sea!", "d_woods": "the Dark Woods!",
 "off": "So off they went.",
 "dec2": "So they decided to",
 "home": "Then Peach and Potato went home to their castle made of",
 "theend": "The end.",
 "c_unicorn": "unicorn!", "c_doctor": "doctor!", "c_astronaut": "astronaut!", "c_mermaid": "mermaid!", "c_superhero": "superhero!", "c_kitty": "kitty cat!",
 "i_pirate": "sing a pirate song.", "i_princess": "do a royal wave.", "i_fairy": "wave the magic wand.", "i_unicorn": "gallop in a rainbow.",
 "i_doctor": "listen with the stethoscope.", "i_dragon": "do a tiny roar.", "i_bee": "buzz in circles.", "i_chef": "cook something yummy.",
 "i_astronaut": "do a slow moon jump.", "i_mermaid": "blow a big bubble.", "i_superhero": "zoom to the rescue.", "i_kitty": "purr and cuddle.",
 # Candy Island
 "ca2": "But the littlest gumdrop was crying. She was lost, and her family lived far across the lemonade river.",
 "ca3": "The only way across was the liquorice bridge. But Pinch the grumpy crab was standing on it.",
 "i_ca": "ask what is wrong.",
 "ca_ask": "They sat down beside him. “Are you all right?” asked Potato.",
 "ca_re": "Pinch was so surprised that he sat down with a bump.",
 "ca5": "And then they saw it. A big lump of sticky toffee was stuck on his claw.",
 "ca6": "“It has been stuck for three days,” sniffed Pinch. “One, two, three.”",
 "o_ca_pull": "pull all together.", "o_ca_drops": "ask the gumdrops to help.",
 "ca_pull": "Peach held the toffee. Potato held Peach. And they pulled. One, two, three!",
 "ca_drops": "The gumdrops hopped over, one by one, and nibbled the toffee all up.",
 "ca7": "Pinch clapped his claws. He had not clapped in three whole days. “Thank you,” he said. “What can I do for you?”",
 "ca8": "Peach and Potato said,",
 "o_ca_come": "“Come with us!”", "o_ca_all": "“Let everybody cross.”",
 "ca_e1": "Pinch put the littlest gumdrop on his back and marched across the bridge. Her family cheered. And Pinch was invited to stay for tea.",
 "ca_e2": "Pinch painted a new sign. It said, Everybody crosses my bridge. And everybody did.",
 "ca_e3": "All the gumdrops climbed onto Pinch. He carried them over the bridge, every single one.",
 "ca_e4": "Pinch had a secret. Under his bridge was a great big pile of sweets. He shared them all, right in the middle of the bridge.",
 # The Moon
 "mo0": "They flew up, up, up in their little rocket, and landed on the Moon.",
 "mo1": "On the Moon, everything was slow and bouncy.",
 "mo2": "Behind a moon rock, somebody was crying. It was a tiny star. She had fallen out of the sky, and her light had gone out.",
 "i_mo": "sit beside her.",
 "mo_ask": "They did not say anything. They just sat down next to her.",
 "mo_re": "The little star peeped out, and almost smiled.",
 "mo3": "“I fell,” said Twinkle. “And look. Up there is the hole where I belong.”",
 "mo4": "The stars made a great big S. S for star. But one piece was missing.",
 "o_mo_rocks": "stack the moon rocks.", "o_mo_comet": "wake the sleepy comet.",
 "mo_rocks": "Peach lifted. Potato held them still. One rock, two rocks, three rocks, four rocks, five.",
 "mo_comet": "In the biggest crater, a comet was fast asleep. They hummed very softly, until he opened one eye.",
 "mo5": "Now they were high enough. But Twinkle's light was still out. And a star cannot go home without her light.",
 "o_mo_hug": "give her a hug.", "o_mo_stars": "ask all the stars to shine on her.",
 "mo_e1": "They hugged her tight. Twinkle glowed pink, all the way to her points. Then she hopped off the top of the tower, and into the sky.",
 "mo_e2": "Every star leaned down and held hands, all the way to the tower. Twinkle climbed up the ladder of stars.",
 "mo_e3": "They hugged her tight, and Twinkle began to glow. The comet flew once around the Moon, and set her gently in her place.",
 "mo_e4": "The stars all shone on Twinkle, until she shone too. Then the comet had an idea. He would be a taxi for any star who ever fell.",
 "mo_h": "And every night, one little star winked at them.",
 # Under the sea
 "se0": "They climbed inside a great big bubble, and floated down, down, down.",
 "se1": "Under the sea, everything was blue and green. Three little fish swam by. A red fish, a yellow fish, and a blue fish.",
 "se2": "Down in the deep, a great big whale lay very still. She opened her mouth to sing. But no song came out.",
 "i_se": "listen closely.",
 "se_ask": "They swam right up to her, and listened.",
 "se_re": "The whale wiggled her great big tail.",
 "se3": "“I called for my baby all night long,” she whispered. “Now my voice is gone. And he is lost in the kelp forest.”",
 "o_se_sing": "sing her song for her.", "o_se_look": "go and look for him.",
 "se_sing": "The shells rang. The octopus drummed with all eight arms. One, two, three, four, five, six, seven, eight. And Peach and Potato sang.",
 "se_look": "They swam into the kelp forest. It was tall and dark and tickly.",
 "se4": "There he was. Two little eyes peeped out of the kelp. But Baby Whale was too scared to swim out in the dark.",
 "o_se_fin": "hold his fin.", "o_se_lights": "ask the lantern fish to light the way.",
 "se_e1": "Peach held one fin, and Potato held the other. Baby Whale sang the whole way home. And when his mother heard him, her own song came back.",
 "se_e2": "The lantern fish lit up, one by one. Baby Whale followed the lights and the music, and the whole sea came to listen.",
 "se_e3": "Peach held Potato. Potato held Baby Whale. And they swam out together, slowly, slowly, into the light.",
 "se_e4": "The lantern fish made a path of little lights, all the way home. And after that, they lit the kelp forest every single night.",
 # The Dark Woods
 "wo1": "The woods were tall and green and twinkly with fireflies. Three mushrooms stood by the path. A small one, a medium one, and a big one.",
 "wo2": "Then, all at once, the fireflies went out. Something big was rustling in the bushes.",
 "i_wo": "say hello.",
 "wo_ask": "Potato took a big breath. “Hello,” she said. “Are you all right in there?”",
 "wo_re": "The bush stopped shaking.",
 "wo3": "Out came a great big furry Grumble. And he was shaking. “I am scared of the dark,” he said.",
 "wo4": "“The fireflies hid because I am so big. Now nobody can see the way home. Not me. Not the bunnies. Nobody.”",
 "o_wo_find": "find the fireflies.", "o_wo_make": "make their own light.",
 "wo_find": "They looked high, and they looked low. And there, inside a hollow log, were all the fireflies. “He is too big,” they whispered. “He will squash us.”",
 "wo_make": "They picked five glowing mushrooms, and put them in a jar. One, two, three, four, five.",
 "wo5": "It was only a little light. And the woods were very big.",
 "o_wo_gentle": "show the Grumble how to be gentle.", "o_wo_high": "let the Grumble hold the light up high.",
 "wo_e1": "The Grumble held out one finger, very, very still. One firefly landed on it. Then another. Then all of them.",
 "wo_e2": "The fireflies rode in the Grumble's fur, right up at the top. He stood as tall as he could. And everybody in the woods could see the way home.",
 "wo_e3": "The Grumble tiptoed down the path and planted the mushrooms, one by one, as softly as he could. The fireflies saw how gentle he was. And they all came back.",
 "wo_e4": "The Grumble lifted the jar up high. Peach and Potato led the way, and the bunnies held on to his fur. It was the brightest parade the woods had ever seen.",
 "wo_h": "And the Grumble was never scared of the dark again. He was too busy being the light.",
}
MOVES = {"pirate": "sang a pirate song.", "princess": "did a royal wave.", "fairy": "waved her magic wand.", "unicorn": "galloped in a rainbow.",
 "doctor": "listened with her stethoscope.", "dragon": "did her tiniest roar.", "bee": "buzzed round and round.", "chef": "cooked something yummy.",
 "astronaut": "did a slow moon jump.", "mermaid": "blew a great big bubble.", "superhero": "zoomed to the rescue.", "kitty": "purred, and gave a cuddle."}
for who in ("Peach","Potato"):
    for cid,t in MOVES.items(): C[f"k_{who.lower()}_{cid}"] = f"{who} {t}"
DOTS = {"go","dec2","home","ca8"}
old=json.load(open("story/clips.json"))
KEEP = ["p1","p2","p3","p4","p6","p7","c_pirate","c_princess","c_fairy","c_dragon","c_bee","c_chef","m_jelly","m_cookies","m_marsh","hi","bye"]
out={kk: old[kk] for kk in KEEP if kk in old}
import os; os.makedirs("full", exist_ok=True)
for kk in KEEP: subprocess.run(["cp", f"story/{kk}.mp3", f"full/{kk}.mp3"], check=True)
for n,(cid,text) in enumerate(C.items()):
    tts = text + "..." if cid in DOTS else text
    samples, sr = k.create(tts, voice=VOICE, speed=.82, lang="en-us")
    sf.write("tmp5.wav", samples, sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tmp5.wav","-ac","1","-b:a","56k",f"full/{cid}.mp3"],check=True)
    out[cid]={"text":text,"dur":round(len(samples)/sr,3),"words":timings(samples,sr,text,"en-us")}
    json.dump(out, open("full/clips.json","w"), ensure_ascii=False)
    print(n, cid, flush=True)
print("DONE", len(out), sum(v["dur"] for v in out.values()))
