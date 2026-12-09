# Cohere Transcribe 2 Nano: transcribe one audio file (offline, CPU)
import sys, time
from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor

model_id = sys.argv[1]            # local folder or "CohereLabs/cohere-transcribe-2.0-nano"
audio = sys.argv[2]               # path or URL
mode = sys.argv[3] if len(sys.argv) > 3 else "verbatim"   # or "clean"

t0 = time.time()
processor = AutoProcessor.from_pretrained(model_id)
model = AutoModelForSpeechSeq2Seq.from_pretrained(model_id)
print(f"model loaded in {time.time()-t0:.1f}s")

t1 = time.time()
inputs = processor.apply_transcription_request(audio, language="en", transcript_mode=mode).to(model.device, dtype=model.dtype)
outputs = model.generate(**inputs)
text = processor.decode(outputs, skip_special_tokens=True, audio_chunk_index=inputs["audio_chunk_index"])[0]
print(f"[{mode}] {text}")
print(f"transcribed in {time.time()-t1:.1f}s")
