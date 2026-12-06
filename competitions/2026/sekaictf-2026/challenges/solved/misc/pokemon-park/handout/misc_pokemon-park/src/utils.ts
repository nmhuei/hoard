import { execSync } from "node:child_process"

export const POKEDEX: Record<string, { name: string; height?: number }> = {
    "0001": { name: "Bulbasaur", height: 0.7 },
    "0006": { name: "Charizard", height: 1.91 },
    "0012": { name: "G-Max Butterfree", height: 0.95 },
    "0018": { name: "Mega Pidgeot", height: 2.18 },
    "0028": { name: "Alolan Sandslash", height: 1 },
    "0036": { name: "Clefable", height: 1.3 },
    "0038": { name: "Alolan Ninetales", height: 1.11 },
    "0059": { name: "Hisuian Arcanine", height: 2 },
    "0078": { name: "Galarian Rapidash", height: 1.65 },
    "0093": { name: "Haunter", height: 1.87 },
    "0133": { name: "Eevee", height: 0.3 },
    "0145": { name: "Galarian Zapdos", height: 2.36 },
    "0148": { name: "Dragonair", height: 1.95 },
    "0181": { name: "Ampharos", height: 1.48 },
    "0197": { name: "Umbreon", height: 1 },
    "0202": { name: "Wobbuffet", height: 1.3 },
    "0282": { name: "Mega Gardevoir", height: 1.7341464 },
    "0303": { name: "Mawile", height: 0.62 },
    "0343": { name: "Baltoy", height: 0.5 },
    "0376": { name: "Metagross", height: 2.6 },
    "0377": { name: "Regirock", height: 1.7 },
    "0395": { name: "Empoleon", height: 1.7 },
    "0411": { name: "Bastiodon", height: 1.3 },
    "0445": { name: "Garchomp", height: 1.95 },
    "0483": { name: "Dialga", height: 5.6 },
    "0700": { name: "Sylveon", height: 0.98 },
    "0718": { name: "Zygarde 10%", height: 1 },
    "0791": { name: "Solgaleo", height: 3.3 },
}

// unhelpfully provided in case you want to read the flag for some reason
export function readFlag() {
    return execSync("/readflag").toString()
}
