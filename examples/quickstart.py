"""Instagram Profile Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_instagram_profile import InstagramProfile

client = InstagramProfile()  # reads SCRAPIER_API_KEY

profile = client.profile("mrbeast")
print(profile["followersCount"], profile["biography"])
print(len(profile["latestPosts"]), "recent posts embedded")
