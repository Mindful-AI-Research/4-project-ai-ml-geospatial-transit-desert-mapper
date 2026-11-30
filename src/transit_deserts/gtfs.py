"""GTFS handling: service calendar, times after 24:00, frequencies expansion, departures.

Conventions (technical, documented in docs/methodology):
- A *run* is one vehicle departure of a trip: ``(trip_id, run_start_s)``.
- ``run_start_s`` is the time (seconds from the start of the service day) at which the run
  leaves its first stop. Times may exceed 86400 (GTFS allows 24:00:00 and beyond) and are
  never wrapped.
- Frequency-based trips (frequencies.txt): runs start at ``start_time + k * headway_secs``
  for every k with ``start < end_time`` (start inclusive, end exclusive). Overlapping windows
  of the same trip do not duplicate a run.
- A *pass* is a run reaching a stop at ``pass_s = run_start_s + offset`` where ``offset`` is
  the stop time relative to the first stop time of the trip in stop_times.txt.
- Departures are scheduled supply, not observed operation.
"""
from __future__ import annotations

import datetime as dt
from typing import Any

import numpy as np
import pandas as pd

WEEKDAY_COLUMNS = (
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
)


def times_to_seconds(series: pd.Series) -> pd.Series:
    """Convert GTFS ``H:MM:SS`` strings (hours may be >= 24) to seconds.

    Blank or missing values become NaN. Malformed values raise ``ValueError``.
    """
    text = series.astype("string").str.strip()
    blank = text.isna() | (text == "")
    out = pd.Series(np.nan, index=series.index, dtype="float64")
    if blank.all():
        return out
    parts = text[~blank].str.split(":", expand=True)
    if parts.shape[1] != 3 or parts.isna().any().any():
        raise ValueError("Invalid GTFS time values (expected H:MM:SS)")
    nums = [pd.to_numeric(parts[col], errors="coerce") for col in range(3)]
    if any(col.isna().any() for col in nums):
        raise ValueError("Invalid GTFS time values (non-numeric)")
    hours, minutes, seconds = nums
    if (hours < 0).any() or (minutes < 0).any() or (minutes > 59).any() or (seconds < 0).any() or (seconds > 59).any():
        raise ValueError("Invalid GTFS time values (out of range)")
    out.loc[~blank] = (hours * 3600 + minutes * 60 + seconds).to_numpy(dtype="float64")
    return out


def parse_time(value: str) -> int:
    """Single ``H:MM:SS`` string to integer seconds (raises on malformed input)."""
    result = times_to_seconds(pd.Series([value]))
    if result.isna().iloc[0]:
        raise ValueError(f"Invalid GTFS time: {value!r}")
    return int(result.iloc[0])


def active_service_ids(
    calendar: pd.DataFrame | None,
    calendar_dates: pd.DataFrame | None,
    service_date: dt.date,
) -> set[str]:
    """service_ids running on ``service_date``.

    calendar.txt contributes services whose date range includes the date and whose weekday
    flag is 1. calendar_dates.txt then adds (exception_type 1) or removes (2) services for
    that exact date.
    """
    ymd = service_date.strftime("%Y%m%d")
    active: set[str] = set()
    if calendar is not None and len(calendar):
        weekday = WEEKDAY_COLUMNS[service_date.weekday()]
        start = calendar["start_date"].astype(str)
        end = calendar["end_date"].astype(str)
        flag = pd.to_numeric(calendar[weekday]).astype(int) == 1
        in_range = (start <= ymd) & (end >= ymd)
        active |= set(calendar.loc[in_range & flag, "service_id"].astype(str))
    if calendar_dates is not None and len(calendar_dates):
        exceptions = calendar_dates[calendar_dates["date"].astype(str) == ymd]
        kind = pd.to_numeric(exceptions["exception_type"]).astype(int)
        active |= set(exceptions.loc[kind == 1, "service_id"].astype(str))
        active -= set(exceptions.loc[kind == 2, "service_id"].astype(str))
    return active


def expand_frequencies(frequencies: pd.DataFrame) -> pd.DataFrame:
    """Expand frequencies.txt rows into runs: columns ``trip_id`` and ``run_start_s``."""
    if frequencies is None or len(frequencies) == 0:
        return pd.DataFrame({"trip_id": pd.Series(dtype="object"), "run_start_s": pd.Series(dtype="float64")})
    freq = frequencies.copy()
    freq["trip_id"] = freq["trip_id"].astype(str)
    start = times_to_seconds(freq["start_time"])
    end = times_to_seconds(freq["end_time"])
    headway = pd.to_numeric(freq["headway_secs"], errors="coerce")
    if start.isna().any() or end.isna().any():
        raise ValueError("frequencies.txt has missing start_time or end_time")
    if headway.isna().any() or (headway <= 0).any():
        raise ValueError("frequencies.txt has a missing or non-positive headway_secs")
    span = (end - start).to_numpy(dtype="float64")
    step = headway.to_numpy(dtype="float64")
    count = np.where(span > 0, np.ceil(span / step), 0).astype(np.int64)
    row = np.repeat(np.arange(len(freq)), count)
    within = np.arange(int(count.sum())) - np.repeat(np.cumsum(count) - count, count)
    run_start = start.to_numpy(dtype="float64")[row] + within * step[row]
    runs = pd.DataFrame({"trip_id": freq["trip_id"].to_numpy()[row], "run_start_s": run_start})
    return runs.drop_duplicates().reset_index(drop=True)


def build_passes(
    stop_times: pd.DataFrame,
    trips: pd.DataFrame,
    service_ids: set[str],
    frequencies: pd.DataFrame | None = None,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Passes of runs at stops for the active services.

    Returns ``(passes, diagnostics)``. ``passes`` has columns trip_id, stop_id, run_start_s,
    pass_s. Rows without usable times are dropped and counted in the diagnostics; nothing is
    imputed silently.
    """
    active_trips = trips.loc[trips["service_id"].astype(str).isin(service_ids), ["trip_id"]].astype(str)
    active_trips = active_trips.drop_duplicates()
    st = stop_times.copy()
    st["trip_id"] = st["trip_id"].astype(str)
    st["stop_id"] = st["stop_id"].astype(str)
    st = st.merge(active_trips, on="trip_id", how="inner")

    has_time_columns = "departure_time" in st.columns or "arrival_time" in st.columns
    diagnostics: dict[str, Any] = {
        "active_trips": int(len(active_trips)),
        "stop_times_rows_active": int(len(st)),
        "stop_times_has_time_columns": bool(has_time_columns),
    }
    if has_time_columns:
        departure = times_to_seconds(st["departure_time"]) if "departure_time" in st.columns else pd.Series(np.nan, index=st.index)
        arrival = times_to_seconds(st["arrival_time"]) if "arrival_time" in st.columns else pd.Series(np.nan, index=st.index)
        st["t"] = departure.fillna(arrival)
    else:
        st["t"] = np.nan
    first = st.groupby("trip_id")["t"].transform("min")
    st["offset"] = st["t"] - first if has_time_columns else 0.0
    diagnostics["stop_times_rows_without_time"] = int(st["t"].isna().sum()) if has_time_columns else 0

    runs = expand_frequencies(frequencies if frequencies is not None else pd.DataFrame())
    runs = runs[runs["trip_id"].isin(set(active_trips["trip_id"]))]
    freq_trips = set(runs["trip_id"]) | (
        set(frequencies["trip_id"].astype(str)) if frequencies is not None and len(frequencies) else set()
    )
    diagnostics["frequency_trips"] = int(len(freq_trips & set(active_trips["trip_id"])))
    diagnostics["frequency_runs"] = int(len(runs))

    usable = st.dropna(subset=["offset"]) if has_time_columns else st
    freq_rows = usable[usable["trip_id"].isin(freq_trips)][["trip_id", "stop_id", "offset"]]
    passes_freq = runs.merge(freq_rows, on="trip_id", how="inner")
    passes_freq["pass_s"] = passes_freq["run_start_s"] + passes_freq["offset"]
    passes_freq = passes_freq[["trip_id", "stop_id", "run_start_s", "pass_s"]]

    scheduled = st[~st["trip_id"].isin(freq_trips)]
    if has_time_columns:
        scheduled = scheduled.dropna(subset=["t"])
        passes_sched = pd.DataFrame({
            "trip_id": scheduled["trip_id"].to_numpy(),
            "stop_id": scheduled["stop_id"].to_numpy(),
            "run_start_s": scheduled.groupby("trip_id")["t"].transform("min").to_numpy(),
            "pass_s": scheduled["t"].to_numpy(),
        })
    else:
        diagnostics["scheduled_rows_dropped_without_times"] = int(len(scheduled))
        passes_sched = pd.DataFrame(columns=["trip_id", "stop_id", "run_start_s", "pass_s"])

    passes = pd.concat([passes_freq, passes_sched], ignore_index=True)
    diagnostics["passes"] = int(len(passes))
    return passes, diagnostics


def passes_in_window(passes: pd.DataFrame, start_s: float, end_s: float) -> pd.DataFrame:
    """Passes with ``start_s <= pass_s < end_s`` (end exclusive; may exceed 86400)."""
    if end_s <= start_s:
        raise ValueError("The service window must have end > start")
    mask = (passes["pass_s"] >= start_s) & (passes["pass_s"] < end_s)
    return passes.loc[mask].reset_index(drop=True)


def stop_departure_counts(window_passes: pd.DataFrame) -> pd.Series:
    """Distinct runs per stop inside the window (index: stop_id)."""
    unique = window_passes.drop_duplicates(["stop_id", "trip_id", "run_start_s"])
    return unique.groupby("stop_id").size().rename("departures")


def sector_departures(window_passes: pd.DataFrame, sector_stops: pd.DataFrame) -> pd.Series:
    """Distinct runs per sector, counting a run once even if it serves several nearby stops.

    ``sector_stops`` has columns ``sector_id`` and ``stop_id``.
    """
    merged = sector_stops.merge(
        window_passes[["stop_id", "trip_id", "run_start_s"]], on="stop_id", how="inner"
    )
    merged = merged.drop_duplicates(["sector_id", "trip_id", "run_start_s"])
    return merged.groupby("sector_id").size().rename("departures_unique_radius")
