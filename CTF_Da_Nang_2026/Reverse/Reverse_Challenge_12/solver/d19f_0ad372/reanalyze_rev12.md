# Rev12 LatticeAuth re-analysis

## Verified model facts
- Exact schema dump with external `tflite` package: input tensor is `float32 [1,16]`; op0 `FULLY_CONNECTED` with fused `RELU`; op1 `FULLY_CONNECTED` with no activation.
- Therefore the previous manual parser/runtime path is correct; this is not a TFLite parsing bug.
- Current d19f model SHA256: `0ad372171fcc693dffd0edfbcb4e8f9fb4d8fdda80545bcf71995d86bf768aec`. Tensor suffix: `3ba30d527d`.
- Output bias `b2=[-36.84275436401367, 39.60539627075195]`, base accept-minus-reject margin if hidden=0: `76.448151`.

## Hidden pair structure
- row0: high_pos=7, low_pos=12, weight_high=8.944705009, weight_low=0.034940254, ratio=256.0, bias=0.721486986
- row1: high_pos=5, low_pos=0, weight_high=8.627298355, weight_low=0.033700384, ratio=256.0, bias=0.648547649
- row2: high_pos=3, low_pos=8, weight_high=6.719028950, weight_low=0.026246207, ratio=256.0, bias=0.822219610
- row3: high_pos=14, low_pos=10, weight_high=5.700731754, weight_low=0.022268483, ratio=256.0, bias=0.617224455
- row4: high_pos=9, low_pos=15, weight_high=5.563140392, weight_low=0.021731017, ratio=256.0, bias=0.841269970
- row5: high_pos=6, low_pos=11, weight_high=7.003414154, weight_low=0.027357087, ratio=256.0, bias=0.560850501
- row6: high_pos=4, low_pos=2, weight_high=7.719739914, weight_low=0.030155234, ratio=256.0, bias=0.349099696
- row7: high_pos=13, low_pos=1, weight_high=5.811353683, weight_low=0.022700600, ratio=256.0, bias=0.516996086

## Assumptions likely wrong
1. `accept = argmax(output) with raw ASCII` is impossible: for raw printable input, hidden activations are huge, and `A*16` already returns false from server.
2. `accept = output[1] > output[0]` under common normalizations was over-tested; many generated candidates satisfy that locally but server still says false.
3. The tensor suffix/hash is not directly the password; flag-shaped and padded variants were tested false in `/api/verify`.
4. Local `/proc` gunicorn source found during triage is an unrelated `/untar` challenge, not this LatticeAuth service.

## Model outputs for sanity probes
### 'AAAAAAAAAAAAAAAA'
- raw: out=[5663.057617, -5528.657227], diff=-11191.714844, active_hidden=8/8
- div255: out=[-7.138096, 9.563276], diff=16.701372, active_hidden=8/8
- printable01: out=[1.283493, 1.337711], diff=0.054218, active_hidden=8/8
- center255: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
- neg_center255: out=[13.468311, -10.563503], diff=-24.031815, active_hidden=8/8
- minus95: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
- neg_minus95: out=[2597.854980, -2534.797852], diff=-5132.652832, active_hidden=8/8
### '                '
- raw: out=[2773.009521, -2705.875000], diff=-5478.884766, active_hidden=8/8
- div255: out=[-18.471621, 20.633013], diff=39.104633, active_hidden=8/8
- printable01: out=[-29.461702, 31.367298], diff=60.829002, active_hidden=8/8
- center255: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
- neg_center255: out=[36.135357, -32.702969], diff=-68.838326, active_hidden=8/8
- minus95: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
- neg_minus95: out=[5487.903320, -5357.579102], diff=-10845.482422, active_hidden=8/8
### '~~~~~~~~~~~~~~~~'
- raw: out=[11005.268555, -10746.524414], diff=-21751.792969, active_hidden=8/8
- div255: out=[13.811745, -10.898952], diff=-24.710697, active_hidden=8/8
- printable01: out=[58.115520, -54.171528], diff=-112.287048, active_hidden=8/8
- center255: out=[-30.492023, 32.373638], diff=62.865662, active_hidden=8/8
- neg_center255: out=[-28.431383, 30.360958], diff=58.792343, active_hidden=8/8
- minus95: out=[2685.432373, -2620.336426], diff=-5305.768555, active_hidden=8/8
- neg_minus95: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
### '0000000000000000'
- raw: out=[4174.245117, -4074.496582], diff=-8248.742188, active_hidden=8/8
- div255: out=[-12.976578, 15.265871], diff=28.242449, active_hidden=8/8
- printable01: out=[-14.554941, 16.807497], diff=31.362438, active_hidden=8/8
- center255: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
- neg_center255: out=[25.145267, -21.968678], diff=-47.113945, active_hidden=8/8
- minus95: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
- neg_minus95: out=[4086.667969, -3988.957764], diff=-8075.625977, active_hidden=8/8
### 'RJaxxxxx9xAOOxx+'
- raw: out=[10465.106445, -10216.848633], diff=-20681.955078, active_hidden=8/8
- div255: out=[11.693466, -8.821785], diff=-20.515251, active_hidden=8/8
- printable01: out=[52.369129, -48.536671], diff=-100.905800, active_hidden=8/8
- center255: out=[-34.516647, 36.427692], diff=70.944336, active_hidden=7/8
- neg_center255: out=[-24.194820, 26.206627], diff=50.401447, active_hidden=8/8
- minus95: out=[2145.270508, -2090.659180], diff=-4235.929688, active_hidden=8/8
- neg_minus95: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
### 'CG<00000O0LEE00W'
- raw: out=[4181.705566, -4082.797852], diff=-8264.503906, active_hidden=8/8
- div255: out=[-12.947319, 15.233315], diff=28.180634, active_hidden=8/8
- printable01: out=[-14.475576, 16.719185], diff=31.194761, active_hidden=8/8
- center255: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
- neg_center255: out=[25.086758, -21.903572], diff=-46.990330, active_hidden=8/8
- minus95: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8
- neg_minus95: out=[4079.207520, -3980.656006], diff=-8059.863281, active_hidden=8/8
### 'ealxxxxxYx\\ccxxQ'
- raw: out=[10472.343750, -10224.990234], diff=-20697.333984, active_hidden=8/8
- div255: out=[11.721848, -8.853718], diff=-20.575565, active_hidden=8/8
- printable01: out=[52.446117, -48.623295], diff=-101.069412, active_hidden=8/8
- center255: out=[-34.464794, 36.366154], diff=70.830948, active_hidden=7/8
- neg_center255: out=[-24.251589, 26.270493], diff=50.522079, active_hidden=8/8
- minus95: out=[2152.508301, -2098.801758], diff=-4251.310059, active_hidden=8/8
- neg_minus95: out=[-36.842754, 39.605396], diff=76.448151, active_hidden=0/8

## Next solve direction
- Treat the challenge as **verifier/preprocessing recovery**, not model parsing.
- Add/keep tools: `.venv_tflite` for exact schema, existing `z3`/`scipy` for constraints, C TFLite runner for runtime agreement.
- Do not bulk-test `/api/verify`; safety/tooling and server rate limits already caused blocks/503. Use offline filtering, then test only 1-3 final candidates manually or via saved script.
- Search path/source route is still valid, but previous common source leaks (`/app.py`, `/main.py`, `/source`, `/.git/HEAD`, `/flag`) were 404. If continuing web route, focus on LatticeAuth-specific assets/routes, not generic brute-force.
