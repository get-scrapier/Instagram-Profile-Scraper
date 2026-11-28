"""Official Python client for the Scrapier ``instagram-profile`` endpoint.

Scrape an Instagram profile: bio, follower counts and latest posts.

Reads a public Instagram profile in one request -- the bio, the follower
and following counts, the external links, and the most recent posts
embedded in the response.

The fastest of the Instagram profile endpoints: the server allows itself
only 30s. For the fuller record use ``scrapier-instagram-profile-full``,
and for computed engagement metrics
``scrapier-instagram-influencer-engagement``.

::

    from scrapier_instagram_profile import InstagramProfile

    client = InstagramProfile(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    profile = client.profile("mrbeast")
    print(profile["followersCount"], profile["biography"])
    print(len(profile["latestPosts"]), "recent posts embedded")

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncInstagramProfile` is the same surface, awaited.

One package per endpoint: this one wraps ``instagram-profile`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncInstagramProfile
from .client import InstagramProfile
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "InstagramProfile",
    "AsyncInstagramProfile",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]
