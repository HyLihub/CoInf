"""Public sketch of CoInf.

The classes below name the two decisions in the paper: which capability
features to watch for a query, and when to stop the small model. They do
not implement either decision.
"""

from coinf.escalator import PrefixEarlyExitEscalator
from coinf.pipeline import CoInf
from coinf.sensor import QueryAdaptiveCapabilitySensor

__all__ = [
    "CoInf",
    "PrefixEarlyExitEscalator",
    "QueryAdaptiveCapabilitySensor",
]
