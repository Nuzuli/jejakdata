"""jejakdata — check your own data footprint, lawfully."""

from .core import Report, check_email, check_phone, check_username

__version__ = "0.1.0"
__all__ = ["Report", "__version__", "check_email", "check_phone", "check_username"]
