# SABLE  ·  Ai

## Challenge
> My spam detector is very smart. It looks at a user's friends, decides which friends matter most, and then confidently announces whether the user is suspicious. I wonder just how many friends you have... ;)

Connection: `nc challs.nusgreyhats.org 38267`

## Handout
```
handout/
├── graph_utils.py
├── model.pt
├── model.py
├── public_graph.json
├── requirements.txt
└── server.py
```

## Analysis
- Model = `SDPAEgoSpamNet`: a single-target graph-attention classifier. The target's feature vector is the query; its neighbors ("friends") are keys/values; forward uses `F.scaled_dot_product_attention` (softmax over neighbors), concatenated with a tanh of the target, into a linear classifier → spam risk = sigmoid(logit).
- Server: baseline target risk ≥ 0.75 (risky). You submit a JSON payload (`validate_and_apply_payload`, ≤ `MAX_PAYLOAD_BYTES`) that edits the graph — add/modify the target's friends ("how many friends you have…"). Win when `risk < THRESHOLD (0.05)` → prints flag.

## Dead ends
- Naive perfect-feature neighbor is blocked by `graph_utils._plausibility_error` which forces a small positive `report`/`ext_link` on high-overlap/high-interaction nodes, preventing a trivially negative logit from a single friend.
