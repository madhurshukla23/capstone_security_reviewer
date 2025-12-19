"""Knowledge base module for security baselines."""

from .baselines import SecurityControl, Severity, BASELINE_REGISTRY
from .kb_manager import KnowledgeBaseManager

__all__ = [
    "SecurityControl",
    "Severity",
    "BASELINE_REGISTRY",
    "KnowledgeBaseManager",
]
