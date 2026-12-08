"""Build a PBIR calendar-date filter; no report writes or runtime acceptance.

The public API accepts inclusive ISO calendar dates and emits >= start AND
< next day after end. Bind the returned filter to the actual slicer/bookmark
through Microsoft authoring. This helper does not filter timestamps by timezone.
"""
from copy import deepcopy
from datetime import date, timedelta


def inclusive_date_range(entity, column, start, end, source="d"):
    for value in (entity, column, source):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Entity, column and source must be nonempty text")
    try:
        first, last = date.fromisoformat(start), date.fromisoformat(end)
        if first.isoformat() != start or last.isoformat() != end or first > last:
            raise ValueError("Dates must be ordered ISO YYYY-MM-DD strings")
        exclusive_end = last + timedelta(days=1)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("Use ordered ISO calendar dates with a representable next day") from exc
    field = {"Column": {"Expression": {"SourceRef": {"Source": source}}, "Property": column}}

    def comparison(kind, day):
        return {"Comparison": {"ComparisonKind": kind, "Left": deepcopy(field),
                               "Right": {"Literal": {"Value": f"datetime'{day.isoformat()}T00:00:00'"}}}}

    return {"Version": 2, "From": [{"Name": source, "Entity": entity, "Type": 0}],
            "Where": [{"Condition": {"And": {"Left": comparison(2, first),
                                               "Right": comparison(3, exclusive_end)}}}]}
