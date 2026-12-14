import os

TEXT = """LOCK THE LOOK
1 SHEET: front/3-4/profile/full,6 faces,4 poses,grey/flat. LOCK verbatim every prompt,never paraphrase: "Mina,9,round face,amber eyes,black bob,red clip L,teal hoodie#0E7C86,mustard shorts#E9B44C,sneakers,4-head,flat2D,thick outline" Swap slots.
2 ANCHOR: sheet=ref each shot(0.75-0.9;LoRA/IP-Adapter if any),fixed seed,same outfit/props/bg. Last approved frame=next first;hold direction/eyeline.
3 SHOT (1 action,3-5s): "[LOCK]+[action/emotion]+[place/time]+[35mm slow push]+[warm light L]+[style] --neg new outfit,extra fingers,morphing face,text"
4 VOICE FIRST: 1 voice ID/clone all lines;pitch/150wpm/accent/energy;time|line|emotion. Final audio first,lip-sync to it;0.3s pauses;music-18dB duck-6 under speech;ambience-24dB;SFX on action.
5 FINISH: reject+regen face/hair/outfit/palette drift,never patch. Deflicker,2x upscale,interpolate 24fps,1 LUT,1920x1080 H.264 16Mbps,AAC320.
6 FIX: drift=ref up,motion down;flicker=shorter,lock bg;lip=re-sync,closer;muddy=hexes,drop LUT."""

os.makedirs("/output", exist_ok=True)
assert 1 <= len(TEXT) <= 1000, len(TEXT)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
