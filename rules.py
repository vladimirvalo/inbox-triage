"""Business rules: how urgent an email is and when it counts as late.

Only plain functions. No AI, no files, no database.
"""


def priority(kind):
    """1 = now, 2 = in the next few hours, 3 = today, 4 = when there is time."""
    if kind == "emergency":
        return 1
    elif kind == "unsorted":
        return 2  # nobody knows what it is yet, so it could be urgent
    elif kind == "complaint":
        return 2
    elif kind == "quote":
        return 3
    elif kind == "booking":
        return 3
    else:
        return 4


def hours_allowed(level):
    """How many hours a customer may wait for an answer."""
    if level == 1:
        return 1
    elif level == 2:
        return 4
    elif level == 3:
        return 24
    else:
        return 72


def is_late(level, hours_waiting):
    return hours_waiting > hours_allowed(level)
