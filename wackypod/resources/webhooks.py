"""
Webhooks Resource
"""

from typing import List, Optional
from ..models import Webhook


class WebhooksResource:
    """
    Webhooks API resource
    """

    def __init__(self, client):
        self.client = client

    def create(
        self,
        url: str,
        events: List[str],
        description: Optional[str] = None
    ) -> Webhook:
        """
        Create a new webhook

        Args:
            url: Webhook URL
            events: List of events to subscribe to
            description: Optional description

        Returns:
            Webhook object (includes secret - save it!)

        Example:
            >>> webhook = client.webhooks.create(
            ...     url='https://example.com/webhook',
            ...     events=['episode.completed'],
            ...     description='My webhook'
            ... )
            >>> print(f"Secret: {webhook.secret}")  # Save this!
        """
        response = self.client.post(
            '/api/webhooks',
            json={
                'url': url,
                'events': events,
                'description': description
            }
        )

        data = response.json()
        return Webhook.from_dict(data['webhook'])

    def list(self) -> List[Webhook]:
        """
        List all webhooks

        Returns:
            List of Webhook objects

        Example:
            >>> webhooks = client.webhooks.list()
        """
        response = self.client.get('/api/webhooks')
        data = response.json()
        return [Webhook.from_dict(wh) for wh in data['webhooks']]

    def get(self, webhook_id: str) -> Webhook:
        """
        Get a webhook by ID

        Args:
            webhook_id: Webhook ID

        Returns:
            Webhook object

        Example:
            >>> webhook = client.webhooks.get('wh_abc123')
        """
        response = self.client.get(f'/api/webhooks/{webhook_id}')
        data = response.json()
        return Webhook.from_dict(data['webhook'])

    def update(
        self,
        webhook_id: str,
        url: Optional[str] = None,
        events: Optional[List[str]] = None,
        description: Optional[str] = None,
        is_active: Optional[bool] = None
    ) -> Webhook:
        """
        Update a webhook

        Args:
            webhook_id: Webhook ID
            url: New webhook URL
            events: New events list
            description: New description
            is_active: Whether webhook is active

        Returns:
            Updated Webhook object

        Example:
            >>> webhook = client.webhooks.update(
            ...     'wh_abc123',
            ...     events=['episode.completed', 'episode.failed']
            ... )
        """
        updates = {}
        if url is not None:
            updates['url'] = url
        if events is not None:
            updates['events'] = events
        if description is not None:
            updates['description'] = description
        if is_active is not None:
            updates['is_active'] = is_active

        response = self.client.patch(
            f'/api/webhooks/{webhook_id}',
            json=updates
        )

        data = response.json()
        return Webhook.from_dict(data['webhook'])

    def delete(self, webhook_id: str) -> bool:
        """
        Delete a webhook

        Args:
            webhook_id: Webhook ID

        Returns:
            True if deleted successfully

        Example:
            >>> client.webhooks.delete('wh_abc123')
        """
        self.client.delete(f'/api/webhooks/{webhook_id}')
        return True

    def test(self, webhook_id: str) -> bool:
        """
        Send a test webhook

        Args:
            webhook_id: Webhook ID

        Returns:
            True if test was sent

        Example:
            >>> client.webhooks.test('wh_abc123')
        """
        self.client.post(f'/api/webhooks/{webhook_id}/test')
        return True

    def get_deliveries(
        self,
        webhook_id: str,
        limit: int = 50,
        offset: int = 0
    ) -> List[dict]:
        """
        Get delivery history for a webhook

        Args:
            webhook_id: Webhook ID
            limit: Maximum results
            offset: Results offset

        Returns:
            List of delivery records

        Example:
            >>> deliveries = client.webhooks.get_deliveries('wh_abc123')
        """
        response = self.client.get(
            f'/api/webhooks/{webhook_id}/deliveries',
            params={'limit': limit, 'offset': offset}
        )

        data = response.json()
        return data['deliveries']
