
# Technical Plan
- **Goal**: Consistent, customizable cartoon avatars via prompt + optional reference.
- **Model**: Start with toon-tuned SD (Real-Cartoon / DreamShaper + LoRAs). Add IP-Adapter for identity.
- **Consistency**: Seed control, reference encoder (IP-Adapter), and textual inversion for usernames.
- **Backend**: FastAPI + Celery + Redis + Postgres, storage on volume.
- **Frontend**: React + Tailwind. Job-based UX w/ polling.
- **Scale**: Horizontal workers, autoscaling, object storage (S3), CDN, rate limits.
- **3D**: Separate worker calling reconstruction tools; GLB artifacts saved alongside 2D results.
