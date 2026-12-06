# Gopher's Adventure!  ·  Rev

## Challenge

> pika pika
>
> Gopher is bored and wants to go out and play!
>
> (press space to jump)

Remote: `http://challs.nusgreyhats.org:33167`

## Handout

```
handout/
├── index.html
├── main.wasm
└── wasm_exec.js
```

## Analysis

- Go/ebiten WASM browser jumper game.
- Flag is computed at runtime (no literal in binary): four magic player-X coords feed a double-sbox key derivation, then `main.rewngfvskjd` XOR-decrypts a 39-byte blob.
- Solved externally by teammate; local RE was in progress and later reproduced statically from `main.wasm` data segments — see `solve/`.

## Dead ends

- Attempting to play the game to trigger the flag normally is impractical; runtime flag computation requires precise X-coord hits.
