"""Calculate filter lifetime in whole days without Home Assistant dependencies."""

from decimal import Decimal
from typing import NamedTuple


class Lifetime(NamedTuple):
    """Estimated service interval and progress through it."""

    total_days: int
    remaining_days: int
    remaining_percent: float


def estimate_lifetime(
    rated_days: int, capacity: float, daily_usage: float, elapsed_days: int
) -> Lifetime:
    """Use the earlier whole-day limit for both the date and the gauge."""
    total_days = rated_days
    if daily_usage > 0:
        # Preserve decimal inputs. For example, float division truncates
        # 550 / 4.4 to 124 whole days instead of 125.
        capacity_days = int(Decimal(str(capacity)) // Decimal(str(daily_usage)))
        total_days = min(rated_days, capacity_days)

    remaining_days = max(0, total_days - elapsed_days)
    percent = round(100 * remaining_days / total_days, 1) if total_days else 0.0
    return Lifetime(total_days, remaining_days, percent)
