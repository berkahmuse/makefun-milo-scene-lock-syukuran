import os

ENTRY = """LOCK: Milo=chubby orange tabby, cream muzzle/paws, 3 forehead stripes, green eyes, nicked left ear, teal scarf, brass bell; round lantern, red tassel. Sheet front/side/3-4 (Nano Banana, seed 4217)=ref every shot.
PROMPT verbatim, swap []: "[LOCK], [action], wet cobblestones, [camera], slate-blue rain vs amber glow, painterly 2D --no extra limbs, changed stripes/scarf, text, humans"
CHAIN: still (ref .85, seed 4217)>approve>Kling image-to-video first+last frame, 5s/24fps/16:9, motion 3/10, CFG 6.5>upscale>LUT; end frame seeds next. Retry: 1 variable.
SOUND+COLOR: rain bed -18dB, piano 3-note motif, lantern hum 220Hz rising at glow, same meow, no dialogue. #243447/#5B7A99>#FFB84D, amber grows/scene.
SCENES: 1 wide street, shakes rain. 2 awning close-up, finds lantern. 3 paw extreme close-up, flicker. 4 tracking, glow gilds puddles. 5 push-in home, window, rain eases.
QC REJECT drift: stripes/ear/scarf/bell/lantern/palette/rain direction/hum pitch; redo scene from approved still."""


def main():
    # Gate: UTF-8 text, 1-1000 characters (this entry: 991).
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
