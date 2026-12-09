"""Hold or fold: finish with the small model, or pass the query to the large one.

Every query starts on the small model. A short warm-up is enough for the
sensor to pick a capability-feature subset. From then on, the escalator
watches that subset's capability-risk score. Folding hands the original query
to the large model and discards the unfinished small-model continuation.
Holding returns the small model's completed response.
"""

from coinf.escalator import PrefixEarlyExitEscalator
from coinf.sensor import QueryAdaptiveCapabilitySensor


class CoInf:
    """Capability-aware collaborative inference between an SLM and an LLM."""

    def __init__(self, small_model=None, large_model=None):
        self.small_model = small_model
        self.large_model = large_model
        self.sensor = QueryAdaptiveCapabilitySensor()
        self.escalator = PrefixEarlyExitEscalator()

    def warmup(self, query):
        """Let the small model produce the short prefix the sensor reads."""
        raise NotImplementedError(
            "The warm-up stage is not part of this release."
        )

    def run(self, query):
        """Collaborate on one query.

        Intended order, none of which is implemented here:

        1. Warm up the small model on ``query``.
        2. Let the sensor choose a capability-feature subset.
        3. Keep decoding, updating the capability-risk score.
        4. Fold to the large model if the escalation boundary is crossed.
        5. Otherwise return the completed small-model response.
        """
        prefix = self.warmup(query)
        feature_subset = self.sensor.select(prefix)
        risk_score = self.escalator.update(prefix, feature_subset)
        if self.escalator.should_escalate(risk_score):
            return self._fold(query)
        return self._hold(query)

    def _hold(self, query):
        """Return the small model's own completed response."""
        raise NotImplementedError(
            "Staying with the small model is not part of this release."
        )

    def _fold(self, query):
        """Stop the small model and answer the same query with the large model."""
        raise NotImplementedError(
            "Escalation to the large model is not part of this release."
        )
