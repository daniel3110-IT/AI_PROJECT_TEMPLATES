"""Deterministic Tier-1 asset generators (stdlib-only, no external APIs).

Modules:
  generate_icon            -> placeholder SVG / PNG icons
  generate_audio           -> synthesized WAV audio cues
  generate_diagram         -> SVG block/flow diagrams from JSON spec
  generate_3d_placeholder  -> Wavefront OBJ placeholder meshes

All scripts run with the plain Python 3 standard library. Optional
third-party accelerators (Pillow / numpy / scipy) are used only when
importable — never required.
"""
