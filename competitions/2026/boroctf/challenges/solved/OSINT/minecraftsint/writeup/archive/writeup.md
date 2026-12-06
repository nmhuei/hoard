# Minecraftsint · OSINT · 100 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{minecraft_snowy_slopes}`

## Challenge

> I was tryna hug these green guys when I noticed how beautiful this biome is. What biome am I in?
>
> (CAREFUL ONLY 3 ATTEMPTS)
> (If necessary, separate any spaces with an underscore)
> Example flag: `boroCTF{minecraft_plains}`

**Handout:** `biome.png` — a Minecraft screenshot showing a winter landscape.

No connection info; fully offline visual OSINT.

## Recon

The handout is a single Minecraft screenshot (`biome.png`, ~1.1 MB). The flavour text mentions "green guys" — creepers — and "how beautiful this biome is", making this a **Minecraft biome identification** challenge.

Key visual features extracted from the screenshot:

- **Steep, snow-covered slopes** with exposed stone cliffs
- **No trees** visible
- **Powder snow** patches (the characteristic lighter-coloured snow that players sink into)
- **Aurora / shader glow** consistent with cold high-altitude biomes
- **Stray skeleton** (a zombie-variant that spawns in cold biomes)
- **Creepers** present (confirming the flavour text's "green guys")

## Vulnerability / key insight

This is a **visual OSINT** / game-knowledge challenge: the image contains enough visual cues to narrow the biome to a single candidate by elimination.

Minecraft has several cold/snowy biomes that look similar at first glance. The elimination path:

| Biome | Ruled out because |
|---|---|
| **Snowy Plains** | Flat terrain — the screenshot shows steep slopes |
| **Grove** | Dense spruce trees are always present — no trees visible |
| **Snowy Taiga** | Requires spruce trees — no trees visible |
| **Ice Spikes** | Distinctive blue ice columns — not present |
| **Frozen Peaks** | Mostly bare stone/ice; packed ice bands; different silhouette |
| **Jagged Peaks** | Extreme jagged stone spires, no snow cover — inconsistent |

What remains: **Snowy Slopes** — a mid-mountain biome with snow-covered smooth hillsides, powder snow pockets, exposed stone, no trees, and spawns Strays. The aurora/shader colour palette is also consistent with a high cold biome.

The general technique: **systematic biome elimination by checking defining visual markers** (terrain shape → vegetation → special blocks → mob spawns). Minecraft biomes each have 2–3 "hard" visual indicators that uniquely identify them; picking the most distinctive feature first (terrain shape, presence/absence of trees) collapses the candidate list fastest.

## Exploitation

This is a purely manual visual-analysis solve — no scripting required.

**Step 1 — Collect visual features from the screenshot:**
- Steep snowy slopes with stone cliff exposures
- No tree cover whatsoever
- Powder snow patches in depressions
- Stray skeleton mob (cold-biome exclusive)
- Creepers (corroborating flavour text)
- Smooth rolling snow coverage (not spiked/jagged terrain)

**Step 2 — Enumerate candidate cold/snowy Minecraft biomes:**
Snowy Plains, Grove, Snowy Taiga, Ice Spikes, Frozen Peaks, Jagged Peaks, Snowy Slopes.

**Step 3 — Eliminate by hard visual markers:**
- Trees present? → eliminates Grove, Snowy Taiga.
- Ice spikes/columns? → eliminates Ice Spikes.
- Flat terrain? → eliminates Snowy Plains.
- Extreme bare-stone jagged spires? → eliminates Jagged Peaks.
- Packed-ice colour bands? → eliminates Frozen Peaks.
- Remaining: **Snowy Slopes**.

**Step 4 — Confirm against Snowy Slopes definition:**
Snowy Slopes spawn powder snow, Strays, Rabbits, and Goats; terrain is gently rolling snow-covered hillsides with stone outcrops; no trees. All consistent.

**Step 5 — Construct flag:**
Biome name "Snowy Slopes" → spaces to underscores → `snowy_slopes` → `boroCTF{minecraft_snowy_slopes}`.

## Flag & lesson

```
boroCTF{minecraft_snowy_slopes}
```

**Why it worked:** Snowy Slopes is uniquely identified by the combination of (a) steep snow-covered terrain with (b) zero tree cover and (c) powder snow pockets — no other Minecraft biome shares all three. The Stray mob reinforces it (cold-biome spawn).

**General lesson:** for game-environment OSINT, build a checklist of the game's biome/region discriminators ranked by how uniquely decisive they are (terrain shape > vegetation presence/absence > special blocks > mob type). Work top-down; the list collapses to one candidate quickly with only 2–3 checks.
