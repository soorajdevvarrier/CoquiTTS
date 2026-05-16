import torch
from torch.serialization import add_safe_globals
from TTS.tts.configs.xtts_config import XttsConfig

# 🛡️ Allow Coqui's XTTS config to load
add_safe_globals([XttsConfig])

from TTS.api import TTS

# Load model
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

# Malayalam speech using your sample voice
tts.tts_to_file(
    text="Hi Friends nammakonn baaleelekk vittalo.",
    speaker_wav="sample.wav",
    language="hi",
    file_path="output.wav"
)

print("✅ Malayalam TTS generated successfully!")
