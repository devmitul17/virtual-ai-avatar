import base64
from kokoro import KPipeline
import numpy as np
import soundfile as sf
import uuid
import os

pipeline = KPipeline(lang_code="a")
audio_dir = "audios"

if not os.path.exists(audio_dir):
    os.makedirs(audio_dir)


def audio_file_to_base64(file_path):
    with open(file_path, "rb") as file:
        data = file.read()
    return base64.b64encode(data).decode("utf-8")


def textToAudio(text, voice):
    try:
        id = uuid.uuid4()
        generator = pipeline(text, voice)

        # Accumulate audio if generator yields multiple parts
        audio_data = None
        for i, (gs, ps, audio) in enumerate(generator):
            print(i, gs, ps)
            if audio_data is None:
                audio_data = audio
            else:
                audio_data = np.concatenate((audio_data, audio))

        file_path = os.path.join(audio_dir, f"{id}.wav")
        sf.write(file_path, audio_data, 24000)
        return audio_file_to_base64(file_path)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None
    finally:
        print("Execution finished.")
