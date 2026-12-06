---
model: claude-opus-4-8[1m]
approach: GeoGuessr-style country ID from a single Street View image — crop signs/horizon, weigh language + terrain + architecture signals
outcome: solved — flag boroCTF{Oman}; no script (manual visual analysis)
---

## Notes

- Handout `Country.png` = Google Street View pano of an automotive-repair strip; only 5 guesses allowed.
- Signals: Arabic+English bilingual signage (Gulf), flat arid sandy terrain, bare rocky mountain silhouette (Al Hajar range), informal blockwork architecture, Street View watermark (© 2026 Google).
- Made crops (in `crops/`: signs, mountains, poles, watermark) to isolate detail.
- Convergence ruled out UAE (more polished/industrial strips) and Saudi (font/landscape differ) -> Oman.
- No single clue decisive; aggregated weak signals before committing with limited guesses.
- Flag: `boroCTF{Oman}`.
