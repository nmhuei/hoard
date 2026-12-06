Manual solve — no automated script captures the flag.

The flag is obtained by reading the X/Twitter profile at https://x.com/SatoshiNakamuda while logged in. The oldest post (Sep 21 2024) reads "The highest point in Japan is breathtaking!" — the answer is Mount Fuji, formatted as boroCTF{Mount_Fuji}.

A Twitter GraphQL API enumeration helper (fetch_tweets.py) was used during the solve to retrieve all posts as JSON without a browser; it is preserved in the main solve/attempt-claude-01/ folder for reference only and is not required to reproduce the flag.
