"""Stop the small model once its capability-risk score crosses a boundary.

After a feature subset has been chosen, decoding continues and a single
capability-risk score is kept for that subset. A higher score means a higher
chance that the small-model answer will be wrong. Crossing the escalation
boundary ends small-model decoding and sends the query to the large model.
If the score stays inside the boundary, the small model is allowed to finish.
"""


class PrefixEarlyExitEscalator:
    """Prefix-time decision to hold the small model or fold to the large model."""

    def update(self, prefix_state, feature_subset):
        """Refresh the capability-risk score for the selected subset.

        Called as the small model produces further tokens. The score and the
        boundary it is compared with are not defined in this release.
        """
        raise NotImplementedError(
            "Capability-risk scoring is not part of this release."
        )

    def should_escalate(self, risk_score):
        """Whether the current score has crossed the escalation boundary."""
        raise NotImplementedError(
            "The escalation boundary is not part of this release."
        )
