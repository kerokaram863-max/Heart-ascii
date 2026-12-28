#!/usr/bin/env python3
"""
3D ASCII Heart - a rotating heart built with pure math,
drawn with "I love you" in dozens of languages.
Run:  python3 heart.py
Press Ctrl+C to stop.
"""
import math, os, sys, time

PHRASES = [
    "I love you", "Te amo", "Je t'aime", "Ich liebe dich", "Ti amo",
    "Eu te amo", "Seni seviyorum", "Aishiteru", "Saranghae", "Wo ai ni",
    "Ya tebya lyublyu", "Kocham cie", "Szeretlek", "Te iubesc",
    "S'agapo", "Ani ohev otach", "Main tumse pyar karta hoon",
    "Ami tomake bhalobashi", "Naan unnai kadhalikkiren", "Mahal kita",
    "Anh yeu em", "Chan rak khun", "Saya cinta kamu", "Ik hou van jou",
    "Jeg elsker dig", "Jag alskar dig", "Jeg elsker deg",
    "Mina rakastan sinua", "Eg elska tig", "Ta gra agam ort",
    "Rwy'n dy garu di", "Miluji te", "Lubim ta", "Volim te",
    "Obicham te", "Te sakam", "Ljubim te", "Ma armastan sind",
    "Es tevi milu", "As tave myliu", "Seni suyemin", "Men seni sevirem",
    "Dostet daram", "Main tenu pyar karda", "Tumi amar bhalobasa",
    "Nakupenda", "Ngiyakuthanda", "Ke a go rata", "Mo ni fe re",
    "A hụrụ m gị n'anya", "Ina son ka", "أحبك", "دوستت دارم",
    "میں تم سے محبت کرتا ہوں", "আমি তোমাকে ভালোবাসি", "사랑해",
    "愛してる", "我爱你", "Я тебя люблю", "Σ' αγαπώ",
]
TEXT = "  ".join(PHRASES) + "  "

def heart_point(u, v):
    """Parametric heart surface (pure math)."""
    x = 16 * math.sin(u) ** 3
    y = 13 * math.cos(u) - 5 * math.cos(2*u) - 2 * math.cos(3*u) - math.cos(4*u)
    # give it volume: scale xy by a profile that bulges in the middle
    bulge = math.sin(v)
    return x * bulge * 0.9, y * bulge * 0.9, 6.5 * math.cos(v) * (0.55 + 0.45 * abs(math.sin(u)))

def render(t, w=110, h=42):
    grid = [[" "] * w for _ in range(h)]
    zbuf = [[-1e9] * w for _ in range(h)]
    # FFT-style smoothing: ease the rotation with summed sines
    rot = t * 0.9 + 0.18 * math.sin(t * 0.7) + 0.07 * math.sin(t * 1.9)
    tilt = 0.32 + 0.10 * math.sin(t * 0.5)
    pulse = 1.0 + 0.045 * math.sin(t * 4.2) + 0.02 * math.sin(t * 8.4)  # heartbeat
    ci = 0
    for iu in range(220):
        u = iu / 220 * 2 * math.pi
        for iv in range(110):
            v = iv / 110 * math.pi
            x, y, z = heart_point(u, v)
            x, y, z = x * pulse, y * pulse, z * pulse
            # rotate around Y, then tilt around X
            xr = x * math.cos(rot) + z * math.sin(rot)
            zr = -x * math.sin(rot) + z * math.cos(rot)
            yr = y * math.cos(tilt) - zr * math.sin(tilt)
            zr = y * math.sin(tilt) + zr * math.cos(tilt)
            # perspective projection
            scale = 46 / (46 - zr)
            sx = int(w/2 + xr * scale * 2.6)
            sy = int(h/2 - yr * scale * 1.35)
            if 0 <= sx < w and 0 <= sy < h and zr > zbuf[sy][sx]:
                zbuf[sy][sx] = zr
                grid[sy][sx] = TEXT[(iu * 7 + iv * 3 + int(t * 14)) % len(TEXT)]
    return "\n".join("".join(row) for row in grid)

if __name__ == "__main__":
    t0 = time.time()
    try:
        while True:
            t = time.time() - t0
            sys.stdout.write("\033[H\033[2J\033[91m" + render(t) + "\033[0m\n")
            sys.stdout.flush()
            time.sleep(1/24)
    except KeyboardInterrupt:
        print("\n❤️")
