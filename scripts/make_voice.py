import json, asyncio, os, subprocess
import edge_tts

async def main():
    with open("public/episode.json",encoding="utf-8") as f:
        data=json.load(f)
    os.makedirs("public/voice_parts",exist_ok=True)
    parts=[]
    for i,s in enumerate(data["scenes"]):
        for lang,text,voice in [
            ("bn",s["line_bn"],"bn-BD-NabanitaNeural"),
            ("en",s["line_en"],"en-US-AriaNeural")
        ]:
            name=f"public/voice_parts/{i:02d}_{lang}.mp3"
            await edge_tts.Communicate(text,voice).save(name)
            parts.append(name)
    with open("public/concat.txt","w",encoding="utf-8") as f:
        for p in parts:
            f.write("file '"+os.path.abspath(p)+"'\\n")
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","public/concat.txt","-c","copy","public/voice.mp3"],check=True)
asyncio.run(main())
