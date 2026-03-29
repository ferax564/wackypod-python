"""
WackyPod SDK Exceptions
"""


class WackyPodError(Exception):
    """Base exception for WackyPod SDK errors"""
    pass


class AuthenticationError(WackyPodError):
    """Raised when authentication fails (invalid API key)"""
    pass


class ValidationError(WackyPodError):
    """Raised when request validation fails"""
    pass


class NotFoundError(WackyPodError):
    """Raised when a resource is not found"""
    pass


class RateLimitError(WackyPodError):
    """Raised when rate limit is exceeded"""
    pass


class ServerError(WackyPodError):
    """Raised when server returns 5xx error"""
    pass
