
# API

## POST /api/generate

Form fields:
- `prompt` (str)
- `style` (str: cartoon|anime|pixar)
- `hair` (str, optional)
- `outfit` (str, optional)
- `color_palette` (str, optional)
- `seed` (int, optional)
- `guidance` (float)
- `steps` (int)
- `width` (int)
- `height` (int)
- `reference` (file, optional)

Response:
```json
{ "id": "job_id", "status": "queued", "prompt": "...", "params": "{}", "image_path": null }
```

## GET /api/jobs/{id}

Response:
```json
{ "id": "job_id", "status": "succeeded", "image_path": "/data/media/gen_123.png" }
```
