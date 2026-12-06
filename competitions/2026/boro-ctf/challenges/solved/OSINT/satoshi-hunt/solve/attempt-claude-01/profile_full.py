#!/usr/bin/env python3
import urllib.request, urllib.parse, json

BEARER = "AAAAAAAAAAAAAAAAAAAAANRILgAAAAAAnNwIzUejRCOuH5E6I8xnZz4puTs%3D1Zv7ttfk8LF81IUq16cHjhLTvJu4FA33AGWWjCpTnA"
gt = json.loads(urllib.request.urlopen(urllib.request.Request(
    "https://api.twitter.com/1.1/guest/activate.json", method="POST",
    headers={"Authorization": "Bearer " + BEARER, "User-Agent": "Mozilla/5.0"}), timeout=20).read())["guest_token"]

v = {"screen_name": "satoshinakamuda"}
f = {"hidden_profile_subscriptions_enabled": True, "subscriptions_verification_info_is_identity_verified_enabled": True,
     "subscriptions_verification_info_verified_since_enabled": True, "highlights_tweets_tab_ui_enabled": True,
     "responsive_web_twitter_article_notes_tab_enabled": True, "subscriptions_feature_can_gift_premium": True,
     "creator_subscriptions_tweet_preview_api_enabled": True, "responsive_web_graphql_skip_user_profile_image_extensions_enabled": False,
     "responsive_web_graphql_timeline_navigation_enabled": True}
url = ("https://api.twitter.com/graphql/G3KGOASz96M-Qu0nwmGXNg/UserByScreenName?variables="
       + urllib.parse.quote(json.dumps(v)) + "&features=" + urllib.parse.quote(json.dumps(f)))
raw = urllib.request.urlopen(urllib.request.Request(url, headers={
    "Authorization": "Bearer " + BEARER, "x-guest-token": gt, "User-Agent": "Mozilla/5.0"}), timeout=20).read().decode()
d = json.loads(raw)
res = d["data"]["user"]["result"]
lg = res.get("legacy", {})
print(json.dumps({
  "rest_id": res.get("rest_id"),
  "name": lg.get("name"), "screen_name": lg.get("screen_name"),
  "description": lg.get("description"), "location": lg.get("location"),
  "url": lg.get("url"), "statuses_count": lg.get("statuses_count"),
  "created_at": lg.get("created_at"),
  "profile_image": lg.get("profile_image_url_https"),
  "profile_banner": lg.get("profile_banner_url"),
  "pinned": lg.get("pinned_tweet_ids_str"),
  "entities": lg.get("entities"),
}, indent=2))
open("/Users/jeromequeck/CTF/competitions/boroctf/challenges/OSINT/far-far-away/solve/profile_raw.json","w").write(raw)
