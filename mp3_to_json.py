import whisper
import json
import os

model = whisper.load_model("small")    

audios = os.listdir("audios/")
os.makedirs("jsons", exist_ok=True)

for audio in audios:
    if("_" in audio):
        number = audio.split("_")[0] 
        title = audio.split("_")[1][:-4]
        print(number, title) 
        result = model.transcribe(audio = f"audios/{audio}",
                              language = "hi",
                              task = "translate",
                              word_timestamps=False)
        
        chunks = []
        for segment in result["segments"]:
            chunks.append({
                "number": number,
                "title": title,
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"]
            })

        chunks_with_metadata = {"chunks": chunks, "text": result["text"]}

        filename = os.path.splitext(audio)[0]
        with open(f"jsons/{filename}.json", "w", encoding="utf-8") as f:
            json.dump(chunks_with_metadata, f, ensure_ascii=False, indent=4)

