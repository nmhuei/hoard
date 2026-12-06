# Victor you're hidding me something  ·  1 point  ·  Steganography

## Challenge
RingZer0 practice challenge — **Steganography**, worth **1** point · author **Cedrick Chaput**. [Challenge page](https://ringzer0ctf.com/challenges/70) (login required).

> Fort heureux l'homme qui trouvera La vérité au travère des noires Abysses d'une âme tourmenter par la Galère d'un amour improbable. Ces âmes que tu rappelles, Mon coeur, ne reviennent pas. Pourquoi donc s'obstinent-elles, Hélas ! à rester là-bas ? Dans les sphères éclatantes, Dans l'azur et les rayons, Sont-elles donc plus contentes Qu'avec nous qui les aimions ? Nous avions sous les tonnelles Une maison près Saint-Leu. Comme les fleurs étaient belles ! Comme le ciel était bleu ! Parmi les feuilles tombées, Nous courions au bois vermeil ; Nous cherchions des scarabées Sur les vieux murs au soleil ; On riait de ce bon rire Qu'Éden jadis entendit, Ayant toujours à se dire Ce qu'on s'était déjà dit ; Je contais la Mère l'Oie ; On était heureux, Dieu sait ! On poussait des cris de joie Pour un oiseau qui passait.

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 recovered the static acrostic: take the first character of each intended line, starting with the four crafted opening lines (`Fort`, `La`, `Abysses`, `Galère`) followed by the line-broken Victor Hugo poem. Candidate: `FLAGCMPHDDSQNUCCPNNSOQACJOOP`.
- The candidate was reproduced through the nonce gate in the sandbox with nonce `VICTOR-CODEX-01-1783090001`; `meta.yml` is set while status remains `solving` pending human RingZer0 submission.

## Dead ends
- Do not use every capitalized token from the flattened README; it adds false initials from internal proper nouns such as `Saint-Leu`, `Mère`, and `Dieu`.
