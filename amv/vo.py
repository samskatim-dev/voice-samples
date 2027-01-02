import asyncio, json, os
import edge_tts

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
VOICE = "ar-LB-RamiNeural"
RATE = "+15%"

LINES = [
    ("line1", "مَحَلَّك عَم بِيبيع، بَس ما حَدا بِلاقيه؟"),
    ("line2", "مَوقِع باسِم مَحَلَّك، يِفتَح مِن الموبايل."),
    ("line3", "مِنيو بِالصُّوَر وَالأَسعار، وَزِرّ وَاتساب لِلطَّلَب."),
    ("line4", "بِتْلاتين دولار بِالسَّنَة، وَجاهِز بِيومِين."),
]


async def synth(text, path):
    for attempt in range(4):
        try:
            c = edge_tts.Communicate(text, VOICE, rate=RATE)
            await c.save(path)
            if os.path.exists(path) and os.path.getsize(path) > 1500:
                return True
        except Exception as e:
            print("retry", attempt, repr(e))
            await asyncio.sleep(3)
    return False


async def main():
    os.makedirs(OUT, exist_ok=True)
    meta = {"voice": VOICE, "rate": RATE, "lines": []}
    for name, text in LINES:
        p = os.path.join(OUT, name + ".mp3")
        ok = await synth(text, p)
        size = os.path.getsize(p) if os.path.exists(p) else 0
        print(name, ok, size)
        meta["lines"].append({"name": name, "text": text, "ok": ok, "bytes": size})
    json.dump(meta, open(os.path.join(OUT, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


asyncio.run(main())
