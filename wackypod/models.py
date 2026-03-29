"""
WackyPod SDK Models
"""

from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime


@dataclass
class Episode:
    """
    Episode model

    Attributes:
        id: Episode ID
        title: Episode title
        description: Episode description
        status: Episode status (queued, processing, ready, error)
        audio_url: URL to audio file
        audio_duration_seconds: Duration in seconds
        word_count: Total word count
        preset: Duration preset
        host_mode: Host mode (single or multi)
        source_type: Source type (url, text, file)
        error_message: Error message (if failed)
        created_at: Creation timestamp
        completed_at: Completion timestamp
    """
    id: str
    status: str
    preset: str
    host_mode: str
    title: Optional[str] = None
    description: Optional[str] = None
    audio_url: Optional[str] = None
    audio_duration_seconds: Optional[int] = None
    word_count: Optional[int] = None
    source_type: Optional[str] = None
    error_message: Optional[str] = None
    created_at: Optional[str] = None
    completed_at: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict) -> 'Episode':
        """Create Episode from API response dict"""
        return cls(
            id=data.get('id'),
            title=data.get('title'),
            description=data.get('description'),
            status=data.get('status'),
            audio_url=data.get('audio_url'),
            audio_duration_seconds=data.get('audio_duration_seconds'),
            word_count=data.get('word_count'),
            preset=data.get('preset'),
            host_mode=data.get('host_mode') or data.get('hostMode'),
            source_type=data.get('source_type'),
            error_message=data.get('error_message'),
            created_at=data.get('created_at') or data.get('createdAt'),
            completed_at=data.get('completed_at') or data.get('completedAt'),
        )


@dataclass
class Webhook:
    """
    Webhook model

    Attributes:
        id: Webhook ID
        url: Webhook URL
        events: List of subscribed events
        description: Webhook description
        is_active: Whether webhook is active
        secret: Webhook secret (only on creation)
        total_deliveries: Total delivery attempts
        successful_deliveries: Successful deliveries
        failed_deliveries: Failed deliveries
        created_at: Creation timestamp
    """
    id: str
    url: str
    events: List[str]
    is_active: bool
    description: Optional[str] = None
    secret: Optional[str] = None
    total_deliveries: Optional[int] = None
    successful_deliveries: Optional[int] = None
    failed_deliveries: Optional[int] = None
    created_at: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict) -> 'Webhook':
        """Create Webhook from API response dict"""
        return cls(
            id=data.get('id'),
            url=data.get('url'),
            events=data.get('events', []),
            description=data.get('description'),
            is_active=data.get('is_active', True),
            secret=data.get('secret'),
            total_deliveries=data.get('total_deliveries'),
            successful_deliveries=data.get('successful_deliveries'),
            failed_deliveries=data.get('failed_deliveries'),
            created_at=data.get('created_at'),
        )


@dataclass
class User:
    """
    User model

    Attributes:
        id: User ID
        email: Email address
        tier: Subscription tier
        created_at: Account creation date
    """
    id: str
    email: str
    tier: str
    created_at: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict) -> 'User':
        """Create User from API response dict"""
        return cls(
            id=data.get('id'),
            email=data.get('email'),
            tier=data.get('tier'),
            created_at=data.get('created_at'),
        )
