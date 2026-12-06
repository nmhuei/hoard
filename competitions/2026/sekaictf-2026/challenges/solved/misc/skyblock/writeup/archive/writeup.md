# skyblock — Misc (357 pts)

**Flag:** `SEKAI{sekai-craft-is-back-in-business-:sunglasses:}`

## Challenge

> Sekai craft got a spinoff, which is... a _very_ cheap version of skyblock!
>
> We even implemented the automated liquidity offers in `/tradebook` for both buying and selling! I wonder if we priced everything correctly though...
>
> Minecraft version: 26.1.2
>
> **Connection:** `skyblock.chals.sekai.team:25565`

No handout files. The challenge is a live Minecraft server (Paper 26.1.2 / protocol 775). The description's italicised hint — *"I wonder if we priced everything correctly"* — signals an economy mispricing bug inside the `/tradebook` system.

## Recon

**Server characteristics (gathered via SLP ping + in-game exploration):**

- Paper 26.1.2, protocol 775, **offline-mode** (player UUIDs in the server list-ping are version-3 MD5 offline UUIDs — no Mojang/Microsoft account required).
- AuthMe plugin with a Minecraft 1.21.6+ pre-join dialog (`show_dialog`) sent during the CONFIGURATION protocol phase. Until a client answers it, the server withholds `finish_configuration` → 30-second "Login timeout" kick.
- `/tradebook` — a custom 90-slot GUI with ~32 pages of listings: **Create Listing**, **Claim Coins**, **Your Listings**, **Next Page**. An automated liquidity bot maintains both bid and ask sides for each item type. Prices are stored as int64.
- NPC merchants (villagers) around the hub: a **fishing merchant** (sells Fishing Rods for a few coins), a **farm merchant**, and a **flag merchant** (sells the "Flag — legendary/mythic material" for **1,000,000 coins**). The flag is obtained from the NPC, not from the tradebook.
- Start balance: 0 coins. Starter inventory: 1 vanilla stone pickaxe (not a listable Skyblock item). The public `/mine` teleports into a void staging chunk — both headless bots and native clients fall to death there; gathering is via the island farm and NPC merchants.

**Tool chain challenge:**

`minecraft-data` (the packet-schema database mineflayer uses) lists protocol 775 but ships **no protocol JSON** for it — the latest schema is 1.21.11 / proto 774. Driving proto 775 raw (hardcoding packet IDs from the server JAR) is error-prone and trips anti-bot behaviour; the right path is a version-translation proxy.

## Vulnerability / key insight

Two independent problems had to be solved, each one a distinct technique:

---

### 1. Bridging a headless client to protocol 775 + answering a 1.21.6+ dialog gate

**Protocol bridge — ViaProxy:**
[ViaProxy](https://github.com/ViaVersion/ViaProxy) (ViaVersion standalone) is a local translation proxy that speaks any historic or recent Minecraft protocol on the server side and presents a stable older protocol to the client. Running it with `--target-version "26.1-26.1.2"` bridges a mineflayer client (connecting at 1.21.11 / proto 774) → proto 775. This is the minimal-friction path when `minecraft-data` lacks the target version's schema.

```
java -jar ViaProxy.jar cli \
  --target-address skyblock.chals.sekai.team:25565 \
  --target-version "26.1-26.1.2" \
  --bind-address 127.0.0.1:25568 \
  --auth-method NONE \
  --proxy-online-mode false
```

**CONFIGURATION-phase dialog gate:**
Minecraft 1.21.6 introduced a `show_dialog` server packet that can be sent while the client is still in the CONFIGURATION state (before `finish_configuration` / play). The server uses this to show an AuthMe register/login form: the dialog has type `minecraft:multi_action`, inputs `password` (+ `confirm` on registration), and one button whose action ID ends in `authme:prejoin-(register|login)/submit`.

A standard mineflayer bot has no dialog-handling code and simply ignores `show_dialog`. The server never sends `finish_configuration` → the bot times out after 30 seconds. The fix is to intercept the raw `show_dialog` packet and reply with a serverbound `custom_click_action` packet.

`minecraft-data` 1.21.11 omits the serverbound body of `custom_click_action`. The wire format (decompiled from `ServerboundCustomClickActionPacket` in the Paper 26.1.2 JAR) is:

- `id` : string (the action ID from the dialog)
- `payload` : `ByteBufCodecs.lengthPrefixed(65536)` wrapping `optionalTagCodec`
  - **Absent** → single byte `0x00`
  - **Present** → VarInt(byteLen) + nameless network-NBT compound `{key: value, ...}`

The dialog inputs (`password`, `confirm`) become string entries in a nameless NBT compound. Encoding them correctly (VarInt length prefix around the raw NBT bytes) unblocks `finish_configuration` → the bot spawns in play state.

---

### 2. Tradebook automated-liquidity mispricing (economy arbitrage)

The `/tradebook` automated-liquidity bot maintains two-sided markets: it posts asks (sell listings) and bids (buy listings) for each Skyblock item. When a player creates a listing at a price the bot's bid can fill, the bot **instantly buys it** (the listing is gone and the coins appear in "Claim Coins" within seconds).

The **Fishing Rod's bid is mispriced to ≥ 1,000,000 coins** (the bot buys at up to ~1 M; it declines at 5 M → the cap is somewhere in [1 M, 5 M)). All other items (Rookie Hoe, Promising Pickaxe, etc.) have low bids — only the rod is mispriced.

This creates a direct arbitrage:

$$\text{profit per rod} = \text{bid} \times (1 - 0.05) = 1{,}000{,}000 \times 0.95 = 950{,}000 \text{ coins}$$

The 5 % tax is the tradebook listing fee. Since the fishing merchant NPC sells Fishing Rods for a small number of coins (far below 950 K), each buy-then-list cycle is massively profitable.

---

## Exploitation

### Step 1 — Launch ViaProxy

```bash
cd solve/attempt-claude-02
java -jar ViaProxy.jar cli \
  --target-address skyblock.chals.sekai.team:25565 \
  --target-version "26.1-26.1.2" \
  --bind-address 127.0.0.1:25568 \
  --auth-method NONE \
  --proxy-online-mode false
```

ViaProxy listens on `127.0.0.1:25568` and translates to proto 775 on the challenge server.

### Step 2 — Connect the bot (bot.cjs) and handle the AuthMe dialog

The bot connects via mineflayer at 1.21.11 through ViaProxy. It intercepts `show_dialog` on the raw packet bus during the CONFIGURATION phase, constructs the correct `custom_click_action` wire bytes, and replies. This unblocks `finish_configuration` and lets the bot spawn.

Key dialog-handling code from `bot.cjs`:

```js
// Build a nameless network NBT compound: 0x0a {0x08 len key len val}... 0x00
function nbtStringCompound(obj) {
  const parts = [Buffer.from([0x0a])];
  for (const [k, v] of Object.entries(obj)) {
    const kb = Buffer.from(k, 'utf8'), vb = Buffer.from(v, 'utf8');
    const kh = Buffer.alloc(3); kh[0] = 0x08; kh.writeUInt16BE(kb.length, 1);
    const vl = Buffer.alloc(2); vl.writeUInt16BE(vb.length, 0);
    parts.push(kh, kb, vl, vb);
  }
  parts.push(Buffer.from([0x00]));
  return Buffer.concat(parts);
}

bot._client.on('packet', (data, meta) => {
  if (meta.name !== 'show_dialog') return;
  const dlg = nbt.simplify(data.dialog);
  const inputs = (dlg.inputs || []).map(i => i.key);
  const act = (dlg.actions || []).find(a => a.action && /\/submit$/.test(a.action.id || ''));
  const id = act && act.action && act.action.id;
  if (!id || dialogHandled) return;
  dialogHandled = true;
  const value = {};
  for (const k of inputs) value[k] = PW;
  // optionalTagCodec: present → VarInt(byteLen) + nameless-NBT
  const payload = inputs.length ? nbtStringCompound(value) : Buffer.from([0x00]);
  bot._client.write('custom_click_action', { id, payload });
});
```

Note: `minecraft-data`'s protocol patch registers `custom_click_action` with `payload -> ["buffer",{countType:"varint"}]` so mineflayer serialises the VarInt length prefix automatically around the raw bytes returned by `nbtStringCompound`.

### Step 3 — Bootstrap coins (human-assisted walk)

The headless bot cannot walk — Paper's move-validation rubber-bands it back to its spawn position when it tries to fly to NPC merchants. The operator connected a native offline-mode client (SKLauncher, free, no paid account needed since the server is offline-mode) and:

1. Cleared the starter island farm (crops) → ~500 coins.
2. Bought gear (Rookie Hoe, Promising Pickaxe) and **2 Fishing Rods** from the fishing merchant NPC.

Account balance after: ~2,813 coins + 2 Fishing Rods in inventory.

### Step 4 — Economy exploit (exsellall.cjs)

With Fishing Rods in the shared account inventory, the stationary bot runs the exploit loop:

```bash
MC_USER=CodexRaw24392 node exsellall.cjs
```

For each rod in inventory it:
1. Opens `/tradebook` → clicks **Create Listing**.
2. Clicks **Fishing Rod** in the item picker.
3. Sends `1000000` as the listing price in chat.
4. The automated-liquidity bot instantly buys the listing.
5. Reopens `/tradebook` → clicks **Claim Coins** → receives 950,000 coins.

Two rods → net gain ~1,900,000 coins. Total on account: ~1,902,813 coins.

### Step 5 — Buy the Flag (human-assisted walk)

The operator logged back in with the native client, walked to the **flag merchant** NPC, and right-clicked to open the shop. The Flag item was listed for 1,000,000 coins. The operator purchased it and the flag appeared in chat:

```
SEKAI{sekai-craft-is-back-in-business-:sunglasses:}
```

### Solve scripts

**`bot.cjs`** — ViaProxy mineflayer bot with CONFIGURATION-phase AuthMe dialog handler. Spawns the bot, handles the register/login dialog, then opens `/tradebook` and dumps the full window state.

**`exsell.cjs`** — Single-rod tradebook exploit: opens Create Listing, picks Fishing Rod, enters price `$PRICE` (default 1,000,000), claims coins, checks Your Listings.

**`exsellall.cjs`** — Multi-rod loop: iterates over all Fishing Rods in inventory and sells each at 1,000,000, claiming after each sale.

## Flag + lesson

`SEKAI{sekai-craft-is-back-in-business-:sunglasses:}`

**Why it worked:** the challenge combined two orthogonal problems. The protocol problem (proto 775 with no schema, plus a CONFIGURATION-phase dialog gate) required knowing that ViaProxy can bridge version gaps for headless bots, and that 1.21.6+ `show_dialog` packets must be answered with a correctly-encoded `custom_click_action` before the server will let the client into the play state. The economy problem was a textbook two-sided-market arbitrage: the server's automated-liquidity bot had an uncapped bid for the Fishing Rod at a price orders of magnitude above its supply cost, letting a player extract ~950,000 coins per rod indefinitely. The lesson: CTF game-economy challenges usually involve exactly this — find the asset with a mispriced automated bid and exploit the spread. The challenge hint (*"I wonder if we priced everything correctly"*) pointed directly at the bot-side bid table.
