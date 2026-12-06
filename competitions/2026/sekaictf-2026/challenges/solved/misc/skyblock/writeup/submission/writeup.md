# skyblock — Misc

**Flag:** `SEKAI{sekai-craft-is-back-in-business-:sunglasses:}`

## 1. Solve script

`writeup/submission/solve/exsellall.cjs` (economy exploit loop — sells all Fishing Rods at 1,000,000 each via `/tradebook`, claims 950,000 coins per rod from the mispriced automated-liquidity bot).
`writeup/submission/solve/bot.cjs` (ViaProxy + mineflayer headless client with CONFIGURATION-phase AuthMe dialog handler — required to get into the server at all).

ViaProxy launch command (proto bridge, run before the bots):
```
java -jar ViaProxy.jar cli --target-address skyblock.chals.sekai.team:25565 \
  --target-version "26.1-26.1.2" --bind-address 127.0.0.1:25568 \
  --auth-method NONE --proxy-online-mode false
```

## 2. TL;DR (≤100 words)

The server (Paper 26.1.2 / proto 775, offline-mode) uses an AuthMe `show_dialog` in the CONFIGURATION phase that must be answered with a serverbound `custom_click_action` packet (correct VarInt-prefixed NBT payload) or the client times out. We bridged mineflayer → proto 775 via ViaProxy 3.4.11. The economy bug: the `/tradebook` automated-liquidity bot has a mispriced bid for Fishing Rods (≥1,000,000 coins). Buy rods from the fishing merchant, list at 1,000,000, collect 950,000 (−5% tax) each — repeat until ≥1,000,000 coins, then buy the Flag from the flag merchant NPC.

## 3. Model + time

**claude-opus-4-8 (1M context)** via the Claude Code CLI. Approximately 1.5 days of wall-clock investigation across 6 attempts (codex-01 through codex-04 + claude-01 for earlier dead-ends; claude-02 for the final headless breakthrough + economy solve). Operator (human) provided the walking steps (bootstrap coins via island farm, buy rods from NPC, and final flag purchase) since the headless bot cannot traverse to merchants due to server-side move validation.

## 4. Steering / prompts

Key human steering that mattered:

- The operator corrected the team's wrong assumption that the server required a paid Minecraft Java Edition account — a live SLP ping showed offline-mode UUIDs, so any username connects. This unblocked the attempt-claude-02 session.
- The operator provided the ViaProxy path after the raw-packet approach (codex sessions) kept tripping anti-bot mitigations. Steering: "Use ViaProxy 3.4.11 to bridge mineflayer at 1.21.11 → proto 775; server is offline-mode."
- The operator pointed the bot at the correct account (`CodexRaw24392`) after noting registration is capped at 1 per IP and the slot was already used.
- After the headless bot solved auth + economy reading, the operator performed the human-in-the-loop steps (island farm clear, NPC merchant visits) using a free offline-mode native client (SKLauncher), because the bot is rubber-banded by Paper's move validation.
