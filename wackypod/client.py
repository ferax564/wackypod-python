"""
WackyPod Python SDK - Main Client
"""

import requests
from typing import Optional
from ._version import __version__
from .resources.episodes import EpisodesResource
from .resources.webhooks import WebhooksResource
from .resources.users import UsersResource
from .exceptions import (
    AuthenticationError,
    ValidationError,
    NotFoundError,
    RateLimitError,
    ServerError,
    WackyPodError,
)


class WackyPod:
    """
    WackyPod API client

    Args:
        api_key: Your WackyPod API key (get from https://wackypod.com/settings/api)
        base_url: API base URL (default: https://api.wackypod.com)
        timeout: Request timeout in seconds (default: 30)

    Example:
        >>> client = WackyPod(api_key='your_api_key')
        >>> episode = client.episodes.create(
        ...     input_type='url',
        ...     input_source='https://example.com/article'
        ... )
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = 'https://api.wackypod.com',
        timeout: int = 30
    ):
        if not api_key:
            raise ValueError('api_key is required')

        self.api_key = api_key
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout

        # Initialize resources
        self.episodes = EpisodesResource(self)
        self.webhooks = WebhooksResource(self)
        self.users = UsersResource(self)

    def _request(
        self,
        method: str,
        path: str,
        **kwargs
    ) -> requests.Response:
        """
        Make an HTTP request to the WackyPod API

        Args:
            method: HTTP method (GET, POST, etc.)
            path: API endpoint path
            **kwargs: Additional arguments for requests

        Returns:
            Response object

        Raises:
            AuthenticationError: Invalid API key
            ValidationError: Invalid request data
            NotFoundError: Resource not found
            RateLimitError: Rate limit exceeded
            ServerError: Server error
            WackyPodError: Other API errors
        """
        url = f"{self.base_url}{path}"

        headers = kwargs.pop('headers', {})
        headers['Authorization'] = f'Bearer {self.api_key}'
        headers['Content-Type'] = 'application/json'
        headers['User-Agent'] = f'WackyPod Python SDK/{__version__}'

        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                timeout=self.timeout,
                **kwargs
            )
        except requests.exceptions.Timeout:
            raise WackyPodError('Request timed out')
        except requests.exceptions.RequestException as e:
            raise WackyPodError(f'Request failed: {str(e)}')

        # Handle errors
        if response.status_code == 401:
            raise AuthenticationError('Invalid API key')
        elif response.status_code == 400:
            error_data = response.json() if response.text else {}
            message = error_data.get('message', 'Invalid request')
            raise ValidationError(message)
        elif response.status_code == 404:
            raise NotFoundError('Resource not found')
        elif response.status_code == 429:
            raise RateLimitError('Rate limit exceeded')
        elif response.status_code >= 500:
            raise ServerError('Server error')
        elif response.status_code >= 400:
            error_data = response.json() if response.text else {}
            message = error_data.get('message', 'API error')
            raise WackyPodError(message)

        return response

    def get(self, path: str, **kwargs):
        """Make a GET request"""
        return self._request('GET', path, **kwargs)

    def post(self, path: str, **kwargs):
        """Make a POST request"""
        return self._request('POST', path, **kwargs)

    def patch(self, path: str, **kwargs):
        """Make a PATCH request"""
        return self._request('PATCH', path, **kwargs)

    def delete(self, path: str, **kwargs):
        """Make a DELETE request"""
        return self._request('DELETE', path, **kwargs)
