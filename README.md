# OpenUltron

Desktop voice companion powered by Stanford OpenJarvis with an offline wake-word detector, speaker-verified microphone gating, a live WebGL2 neural orb HUD, NVIDIA Nemotron + OpenRouter routing via OmniRoute, and automatic Ollama local fallback.

<p align="center">
<img width="1280" height="400" alt="images1" src="https://github.com/user-attachments/assets/ed8f4f72-ebbc-4ebd-893c-cd0f3414d0f5" />
<img width="1292" height="380" alt="images2" src="https://github.com/user-attachments/assets/8f715a43-8caa-445d-914b-24c7006d513b" />


## Voice ID and Offline Wake Engine
On first launch, Ultron enrolls three short spoken phrases into a local speaker embedding stored under `~/.openjarvis` so television audio, media playback, and third-party voices cannot trigger commands. Speech capture pairs an offline wake-word detector with `faster-whisper` transcription and an instant local fast-path (~0.1s) for volume, display brightness, media controls, and application launching.

<p align="center">
<img width="1900" height="868" alt="images3" src="https://github.com/user-attachments/assets/a2b7c116-f6bb-4e22-a604-ed29197a2d1e" />
<img width="1328" height="768" alt="images4" src="https://github.com/user-attachments/assets/d80d3092-a494-43be-a59f-a07e8e0ec9ed" />


## Neural Orb States and OpenJarvis Stack
The `/ultron` HUD renders a real-time WebGL2 particle cloud alongside an optional Sentinel hologram look, transitioning smoothly across idle, wake-flush, listening ripple, variable-effort thinking sheets, counter-rotating tool rings, and voice-synced speech pulses while streaming token events from `/v1/ultron/reply/stream`.

<p align="center">
<img width="968" height="608" alt="images5" src="https://github.com/user-attachments/assets/46811bf8-6af9-4824-ba86-00d53be6edc1" />


- **Loopback isolation**: assistant server (`127.0.0.1:8000`), OmniRoute (`127.0.0.1:20128`), and Ollama (`127.0.0.1:11434`) stay bound strictly to localhost with secret/OTP/card redaction and spoken confirmation gates for sensitive actions.
- **Zero-cost cloud + offline brain**: routes NVIDIA Nemotron (`nvapi-*`) and OpenRouter `:free` tiers first, then fails over transparently to local Ollama models such as `qwen3.5:2b`.
- **Included runtime module**: see [`openultron_core/`](files/openultron_core/) and test via `python -m openultron_core.cli status`.
