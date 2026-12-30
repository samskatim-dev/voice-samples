import asyncio, json, os
import edge_tts

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

VOICES = [
    ("01-male-lebanese-rami", "ar-LB-RamiNeural", "لبناني"),
    ("02-male-syrian-laith", "ar-SY-LaithNeural", "سوري"),
    ("03-male-jordanian-taim", "ar-JO-TaimNeural", "أردني"),
    ("04-male-saudi-hamed", "ar-SA-HamedNeural", "سعودي"),
    ("05-male-egyptian-shakir", "ar-EG-ShakirNeural", "مصري"),
    ("06-male-kuwaiti-fahed", "ar-KW-FahedNeural", "كويتي"),
]
TEXT = (
    "ماذا لو سمعت أفكار الناس؟\n"
    "جرّبتها بالمدرسة...\n"
    "كل الناس عم يفكّروا بالفطور!\n"
    "إلّا واحد... عم يفكّر بشي غريب.\n"
    "خَمِّن شو عم يفكّر فيه؟"
)


async def synth(voice, path):
    for attempt in range(3):
        try:
            c = edge_tts.Communicate(TEXT, voice, rate="+0%")
            await c.save(path)
            if os.path.exists(path) and os.path.getsize(path) > 2000:
                return True
        except Exception as e:
            print("retry", voice, attempt, repr(e))
            await asyncio.sleep(3)
    return False


async def main():
    os.makedirs(OUT, exist_ok=True)
    meta = []
    for name, voice, dialect in VOICES:
        p = os.path.join(OUT, name + ".mp3")
        ok = await synth(voice, p)
        size = os.path.getsize(p) if os.path.exists(p) else 0
        print(name, voice, ok, size)
        meta.append({"file": name + ".mp3", "voice": voice, "dialect": dialect, "ok": ok, "bytes": size})
    json.dump({"text": TEXT, "voices": meta}, open(os.path.join(OUT, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


asyncio.run(main())
