#!/usr/bin/env python3
import urllib.request, urllib.parse, json

BEARER = "AAAAAAAAAAAAAAAAAAAAANRILgAAAAAAnNwIzUejRCOuH5E6I8xnZz4puTs%3D1Zv7ttfk8LF81IUq16cHjhLTvJu4FA33AGWWjCpTnA"

def get(url, headers):
    req = urllib.request.Request(url, headers=headers)
    return urllib.request.urlopen(req, timeout=20).read().decode()

# guest token
gt = json.loads(urllib.request.urlopen(urllib.request.Request(
    "https://api.twitter.com/1.1/guest/activate.json", method="POST",
    headers={"Authorization": "Bearer " + BEARER, "User-Agent": "Mozilla/5.0"}), timeout=20).read())["guest_token"]
print("guest_token ok")

UID = "1837294040489836544"
variables = {"userId": UID, "count": 20, "includePromotedContent": False,
             "withQuickPromoteEligibilityTweetFields": False, "withVoice": False, "withV2Timeline": True}
features = {"responsive_web_graphql_exclude_directive_enabled": True, "verified_phone_label_enabled": False,
 "creator_subscriptions_tweet_preview_api_enabled": True, "responsive_web_graphql_timeline_navigation_enabled": True,
 "responsive_web_graphql_skip_user_profile_image_extensions_enabled": False, "c9s_tweet_anatomy_moderator_badge_enabled": True,
 "tweetypie_unmention_optimization_enabled": True, "responsive_web_edit_tweet_api_enabled": True,
 "graphql_is_translatable_rweb_tweet_is_translatable_enabled": True, "view_counts_everywhere_api_enabled": True,
 "longform_notetweets_consumption_enabled": True, "responsive_web_twitter_article_tweet_consumption_enabled": True,
 "tweet_awards_web_tipping_enabled": False, "freedom_of_speech_not_reach_fetch_enabled": True,
 "standardized_nudges_misinfo": True, "tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled": True,
 "rweb_video_timestamps_enabled": True, "longform_notetweets_rich_text_read_enabled": True,
 "longform_notetweets_inline_media_enabled": True, "responsive_web_media_download_video_enabled": False,
 "responsive_web_enhance_cards_enabled": False}

url = ("https://api.twitter.com/graphql/V7H0Ap3_Hh2FyS75OCDO3Q/UserTweets?variables="
       + urllib.parse.quote(json.dumps(variables)) + "&features=" + urllib.parse.quote(json.dumps(features)))
hdr = {"Authorization": "Bearer " + BEARER, "x-guest-token": gt, "User-Agent": "Mozilla/5.0"}
try:
    raw = get(url, hdr)
except Exception as e:
    print("UserTweets err:", e)
    raw = "{}"
d = json.loads(raw)

def walk(o):
    if isinstance(o, dict):
        lg = o.get("legacy")
        if isinstance(lg, dict) and "full_text" in lg:
            print("TWEET:", lg.get("full_text"))
            print("  created:", lg.get("created_at"))
            for m in lg.get("extended_entities", {}).get("media", []):
                print("  MEDIA:", m.get("media_url_https"), m.get("type"), "alt=", m.get("ext_alt_text"))
            if lg.get("place"):
                print("  PLACE:", json.dumps(lg["place"]))
            for ent in lg.get("entities", {}).get("hashtags", []):
                print("  HASHTAG:", ent.get("text"))
            for ent in lg.get("entities", {}).get("urls", []):
                print("  URL:", ent.get("expanded_url"))
            print()
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)

walk(d)
open("/Users/jeromequeck/CTF/competitions/boroctf/challenges/OSINT/far-far-away/solve/tweets_raw.json","w").write(raw)
print("=== saved raw -> tweets_raw.json (%d bytes) ===" % len(raw))
