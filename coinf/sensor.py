"""Choose which capability evidence to trust for one query.

A small model reveals different clues on different queries. Some of those
clues, read from its predictive distribution during a short warm-up, already
hint at whether the eventual answer will be right. The helpful subset changes
with the query, so the sensor's job is to make that choice before the rest
of the answer is generated.
"""


class QueryAdaptiveCapabilitySensor:
    """Query-adaptive selection of a capability-feature subset."""

    def select(self, warmup_prefix):
        """Return the feature subset to monitor for this query.

        ``warmup_prefix`` is the short stretch of small-model decoding that
        happens before the rest of the response. What the subset contains,
        and how it is chosen, is intentionally unspecified here.
        """
        raise NotImplementedError(
            "Query-adaptive feature selection is not part of this release."
        )
