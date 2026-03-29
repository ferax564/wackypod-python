"""
Users Resource
"""

from ..models import User


class UsersResource:
    """
    Users API resource
    """

    def __init__(self, client):
        self.client = client

    def get_profile(self) -> User:
        """
        Get the authenticated user's profile

        Returns:
            User object

        Example:
            >>> user = client.users.get_profile()
            >>> print(f"Tier: {user.tier}")
        """
        response = self.client.get('/api/user/profile')
        data = response.json()
        return User.from_dict(data['user'])

    def get_quota(self) -> dict:
        """
        Get the authenticated user's quota information

        Returns:
            Quota dict with usage information

        Example:
            >>> quota = client.users.get_quota()
            >>> print(f"Episodes used: {quota['episodes_used']}/{quota['episodes_limit']}")
        """
        response = self.client.get('/api/user/quota')
        data = response.json()
        return data['quota']
