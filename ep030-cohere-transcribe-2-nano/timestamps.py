# Cohere Transcribe 2 Nano: word-level timestamps (10 ms resolution)
import sys
from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor

model_id, audio = sys.argv[1], sys.argv[2]
processor = AutoProcessor.from_pretrained(model_id)
model = AutoModelForSpeechSeq2Seq.from_pretrained(model_id)
inputs = processor.apply_transcription_request(audio, language="en").to(model.device, dtype=model.dtype)
outputs = model.generate(**inputs, return_alignment_logits=True)
texts = processor.decode(outputs.sequences, skip_special_tokens=True)
ts = processor.align_word_timestamps(texts, outputs.alignment_logits, inputs["attention_mask"],
                                     language="en", audio_chunk_index=inputs["audio_chunk_index"])
for w in ts[0]["chunks"][:8]:
    print(f'{w["timestamp"][0]:6.2f}s - {w["timestamp"][1]:6.2f}s  {w["text"]}')
