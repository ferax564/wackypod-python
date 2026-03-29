"""
Episodes Resource
"""

import time
import json
from typing import Optional, List
from ..models import Episode


class EpisodesResource:
    """
    Episodes API resource
    """

    def __init__(self, client):
        self.client = client

    def create(
        self,
        input_type: str,
        input_source: str,
        preset: str = 'standard',
        host_mode: str = 'single',
        voice_style: str = 'professional',
        voice_pair: str = 'expert-curious'
    ) -> Episode:
        """
        Create a new episode

        Args:
            input_type: Content type ('url' or 'text')
            input_source: URL or text content
            preset: Duration preset ('quick', 'standard', 'deep', 'extended')
            host_mode: Host mode ('single' or 'multi')
            voice_style: Voice style for single host
            voice_pair: Voice pair for multi host

        Returns:
            Episode object

        Example:
            >>> episode = client.episodes.create(
            ...     input_type='url',
            ...     input_source='https://example.com/article',
            ...     preset='standard'
            ... )
        """
        response = self.client.post(
            '/api/episodes',
            json={
                'input': {
                    'type': input_type,
                    'source': input_source
                },
                'preset': preset,
                'hostMode': host_mode,
                'voiceStyle': voice_style,
                'voicePair': voice_pair
            }
        )

        data = response.json()
        return Episode.from_dict(data['episode'])

    def get(self, episode_id: str) -> Episode:
        """
        Get an episode by ID

        Args:
            episode_id: Episode ID

        Returns:
            Episode object

        Example:
            >>> episode = client.episodes.get('ep_abc123')
        """
        response = self.client.get(f'/api/episodes/{episode_id}')
        data = response.json()
        return Episode.from_dict(data['episode'])

    def list(
        self,
        status: Optional[str] = None,
        limit: int = 50
    ) -> List[Episode]:
        """
        List episodes

        Args:
            status: Filter by status (optional)
            limit: Maximum number of results (default: 50)

        Returns:
            List of Episode objects

        Example:
            >>> episodes = client.episodes.list(status='ready', limit=10)
        """
        params = {'limit': limit}
        if status:
            params['status'] = status

        response = self.client.get('/api/episodes', params=params)
        data = response.json()
        return [Episode.from_dict(ep) for ep in data['episodes']]

    def delete(self, episode_id: str) -> bool:
        """
        Delete an episode

        Args:
            episode_id: Episode ID

        Returns:
            True if deleted successfully

        Example:
            >>> client.episodes.delete('ep_abc123')
        """
        self.client.delete(f'/api/episodes/{episode_id}')
        return True

    def wait_for_completion(
        self,
        episode_id: str,
        timeout: int = 600,
        poll_interval: int = 5
    ) -> Episode:
        """
        Wait for an episode to complete processing

        Args:
            episode_id: Episode ID
            timeout: Maximum time to wait in seconds (default: 600)
            poll_interval: Seconds between status checks (default: 5)

        Returns:
            Completed Episode object

        Raises:
            TimeoutError: If episode doesn't complete within timeout
            WackyPodError: If episode fails

        Example:
            >>> episode = client.episodes.create(...)
            >>> episode = client.episodes.wait_for_completion(episode.id)
            >>> print(f"Episode ready: {episode.audio_url}")
        """
        start_time = time.time()

        while True:
            episode = self.get(episode_id)

            if episode.status == 'ready':
                return episode
            elif episode.status == 'error':
                from ..exceptions import WackyPodError
                raise WackyPodError(f"Episode failed: {episode.error_message}")

            elapsed = time.time() - start_time
            if elapsed >= timeout:
                raise TimeoutError(f"Episode did not complete within {timeout} seconds")

            time.sleep(poll_interval)
