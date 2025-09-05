
# 3D Expansion Roadmap

1. **Structured Prompts & Keypoints**
   - Use OpenPose / face landmarks to maintain identity and pose.

2. **Single-view to Mesh**
   - Evaluate **PIFuHD**, **SMPL/PIXIE** parametric reconstructions.
   - For toon, experiment with **Anime3D**-style pipelines or neural splats.

3. **Texturing & Stylization**
   - Bake textures from 2D outputs; use neural texture optimization to retain toon lines.

4. **Rigging & Export**
   - Auto-rig (Mixamo/AccuRig) → export GLB/FBX.

5. **Prototype**
   - A worker stub can call a 3D service and persist `.glb` next to the PNG.
