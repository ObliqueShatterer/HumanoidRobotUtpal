import json, queue, sounddevice as sd, vosk
sd.default.device = 2, 0
MODEL_DIR = "model/en-in"
SAMPLE_RATE = 16000
BLOCK = 8000   # 0.5 s

q = queue.Queue()
model = vosk.Model(MODEL_DIR)
rec = vosk.KaldiRecognizer(model, SAMPLE_RATE)

def callback(indata, frames, time, status):
    q.put(bytes(indata))

def listen(timeout=7):
    with sd.RawInputStream(samplerate=SAMPLE_RATE, blocksize=BLOCK,
                           device=None, channels=1, dtype='int16',
                           callback=callback):
        for _ in range(int(timeout * SAMPLE_RATE / BLOCK)):
            data = q.get()
            if rec.AcceptWaveform(data):
                res = json.loads(rec.Result())
                if res.get("text"):
                    return res["text"]
        return json.loads(rec.FinalResult()).get("text", "")