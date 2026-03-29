"""
WackyPod Python SDK

Official Python client library for the WackyPod API.
Transform any content into professional podcasts using AI.

Example usage:
    from wackypod import WackyPod

    client = WackyPod(api_key='your_api_key_here')

    # Create an episode
    episode = client.episodes.create(
        input_type='url',
        input_source='https://example.com/article',
        preset='standard'
    )

    # Wait for completion
    episode = client.episodes.wait_for_completion(episode.id)

    print(f"Episode ready: {episode.title}")
    print(f"Audio URL: {episode.audio_url}")
"""

from ._version import __version__
from .client import WackyPod
from .exceptions import (
    WackyPodError,
    AuthenticationError,
    ValidationError,
    NotFoundError,
    RateLimitError,
    ServerError,
)
from .models import Episode, Webhook, User

__all__ = [
    'WackyPod',
    'WackyPodError',
    'AuthenticationError',
    'ValidationError',
    'NotFoundError',
    'RateLimitError',
    'ServerError',
    'Episode',
    'Webhook',
    'User',
]
