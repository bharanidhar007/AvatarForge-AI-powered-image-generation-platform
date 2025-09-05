
# Configure a Model Backend

Choose one of four backends via `.env` → `MODEL_BACKEND`.

## 1) Diffusers (Local GPU)

- Requires an NVIDIA GPU and CUDA drivers.
- Set `MODEL_BACKEND=DIFFUSERS`
- Choose a toon model: e.g. `SG161222/Real-Cartoon`, `Lykon/dreamshaper`, or style-specific LoRAs.
- Optional: enable ControlNet / IP-Adapter for reference consistency.

## 2) AUTOMATIC1111

- Run A1111 with `--api` and ensure `A1111_BASE_URL` is reachable (e.g., `http://localhost:7860`).
- Set `MODEL_BACKEND=AUTOMATIC1111`.

## 3) ComfyUI

- Deploy a workflow and expose a simple `/generate` endpoint (community bridges exist).
- Set `MODEL_BACKEND=COMFYUI` and `COMFYUI_BASE_URL`.

## 4) Replicate

- Set `MODEL_BACKEND=REPLICATE`, configure `REPLICATE_API_TOKEN`, and `REPLICATE_MODEL` with a version hash.
