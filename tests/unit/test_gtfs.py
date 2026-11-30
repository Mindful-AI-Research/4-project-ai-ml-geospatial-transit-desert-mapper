"""GTFS conventions: times after 24:00, calendar exceptions, frequencies, run deduplication.

All identifiers and times are SYNTHETIC. The dates 2026-11-23 (Monday) and 2026-11-28
(Saturday) are used only to exercise the calendar logic.
"""
from __future__ import annotations

import datetime as dt

import pandas as pd
import pytest

from transit_deserts.gtfs import (
    active_service_ids,
    build_passes,
    expand_frequencies,
    parse_time,
    passes_in_window,
    sector_departures,
    stop_departure_counts,
    times_to_seconds,
)

MONDAY = dt.date(2026, 11, 23)
SATURDAY = dt.date(2026, 11, 28)


def calendar() -> pd.DataFrame:
    return pd.DataFrame({
        "service_id": ["WK", "WE"],
        "monday": [1, 0], "tuesday": [1, 0], "wednesday": [1, 0], "thursday": [1, 0],
        "friday": [1, 0], "saturday": [0, 1], "sunday": [0, 1],
        "start_date": ["20260101", "20260101"], "end_date": ["20261231", "20261231"],
    })


def test_times_after_midnight_are_not_wrapped():
    assert parse_time("25:30:00") == 25 * 3600 + 30 * 60
    assert parse_time("00:00:00") == 0


def test_blank_time_is_missing_not_zero():
    result = times_to_seconds(pd.Series(["06:00:00", "", None]))
    assert result.iloc[0] == 21600
    assert result.iloc[1:].isna().all()


@pytest.mark.parametrize("bad", ["6h", "06:61:00", "06:00:99", "aa:bb:cc"])
def test_malformed_time_raises(bad):
    with pytest.raises(ValueError):
        parse_time(bad)


def test_calendar_selects_by_weekday():
    assert active_service_ids(calendar(), None, MONDAY) == {"WK"}
    assert active_service_ids(calendar(), None, SATURDAY) == {"WE"}


def test_calendar_respects_date_range():
    cal = calendar()
    cal["end_date"] = "20260101"
    assert active_service_ids(cal, None, MONDAY) == set()


def test_calendar_dates_remove_and_add():
    exceptions = pd.DataFrame({
        "service_id": ["WK", "EX"], "date": ["20261123", "20261123"], "exception_type": [2, 1],
    })
    assert active_service_ids(calendar(), exceptions, MONDAY) == {"EX"}
    assert active_service_ids(calendar(), exceptions, SATURDAY) == {"WE"}


def test_calendar_dates_alone_can_define_service():
    exceptions = pd.DataFrame({"service_id": ["ONLY"], "date": ["20261123"], "exception_type": [1]})
    assert active_service_ids(None, exceptions, MONDAY) == {"ONLY"}
    assert active_service_ids(None, exceptions, SATURDAY) == set()


def freq(start: str, end: str, headway: int, trip: str = "F") -> pd.DataFrame:
    return pd.DataFrame({"trip_id": [trip], "start_time": [start], "end_time": [end], "headway_secs": [headway]})


def test_frequency_start_inclusive_end_exclusive():
    runs = expand_frequencies(freq("06:00:00", "07:00:00", 1800))
    assert runs["run_start_s"].tolist() == [21600, 23400]  # 07:00:00 itself is not a run


def test_frequency_count_is_ceiling_of_span_over_headway():
    runs = expand_frequencies(freq("06:00:00", "06:58:20", 1200))  # span 3500 s
    assert len(runs) == 3


def test_overlapping_frequency_windows_do_not_duplicate_runs():
    both = pd.concat([freq("06:00:00", "07:00:00", 1800), freq("06:00:00", "06:30:00", 1800)], ignore_index=True)
    assert len(expand_frequencies(both)) == 2


def test_frequency_runs_beyond_midnight_are_kept():
    runs = expand_frequencies(freq("23:00:00", "25:00:00", 3600))
    assert runs["run_start_s"].tolist() == [23 * 3600, 24 * 3600]


@pytest.mark.parametrize("headway", [0, -5])
def test_non_positive_headway_is_rejected(headway):
    with pytest.raises(ValueError):
        expand_frequencies(freq("06:00:00", "07:00:00", headway))


def test_empty_frequencies_give_empty_runs():
    assert len(expand_frequencies(pd.DataFrame())) == 0


def tables():
    trips = pd.DataFrame({"trip_id": ["F", "S", "W"], "service_id": ["WK", "WK", "WE"]})
    stop_times = pd.DataFrame({
        "trip_id": ["F", "F", "S", "S", "W"],
        "stop_id": ["P1", "P2", "P1", "P2", "P1"],
        "arrival_time": ["00:00:00", "00:05:00", "08:00:00", "08:10:00", "09:00:00"],
        "departure_time": ["00:00:00", "00:05:00", "08:00:00", "08:10:00", "09:00:00"],
    })
    return trips, stop_times


def test_only_active_services_produce_passes():
    trips, stop_times = tables()
    passes, _ = build_passes(stop_times, trips, {"WK"}, freq("06:00:00", "07:00:00", 1800))
    assert set(passes["trip_id"]) == {"F", "S"}  # W belongs to the weekend service


def test_frequency_trip_uses_offsets_from_first_stop():
    trips, stop_times = tables()
    passes, diag = build_passes(stop_times, trips, {"WK"}, freq("06:00:00", "07:00:00", 1800))
    f = passes[passes["trip_id"] == "F"].sort_values(["run_start_s", "pass_s"])
    assert f["pass_s"].tolist() == [21600, 21900, 23400, 23700]
    assert diag["frequency_runs"] == 2


def test_scheduled_trip_pass_times_come_from_stop_times():
    trips, stop_times = tables()
    passes, _ = build_passes(stop_times, trips, {"WK"}, None)
    s = passes[passes["trip_id"] == "S"].sort_values("pass_s")
    assert s["pass_s"].tolist() == [8 * 3600, 8 * 3600 + 600]
    assert set(s["run_start_s"]) == {8 * 3600}


def test_missing_time_columns_are_reported_not_invented():
    trips, stop_times = tables()
    bare = stop_times[["trip_id", "stop_id"]]
    passes, diag = build_passes(bare, trips, {"WK"}, None)
    assert len(passes) == 0
    assert diag["stop_times_has_time_columns"] is False
    assert diag["scheduled_rows_dropped_without_times"] > 0


def test_rows_without_time_are_dropped_and_counted():
    trips, stop_times = tables()
    stop_times.loc[3, ["arrival_time", "departure_time"]] = [None, None]
    _, diag = build_passes(stop_times, trips, {"WK"}, None)
    assert diag["stop_times_rows_without_time"] == 1


def test_window_end_is_exclusive():
    passes = pd.DataFrame({
        "trip_id": ["a", "b", "c"], "stop_id": ["P1"] * 3,
        "run_start_s": [100.0, 200.0, 300.0], "pass_s": [100.0, 200.0, 300.0],
    })
    selected = passes_in_window(passes, 100, 300)
    assert selected["pass_s"].tolist() == [100.0, 200.0]


def test_window_must_have_positive_length():
    with pytest.raises(ValueError):
        passes_in_window(pd.DataFrame({"pass_s": [1.0]}), 10, 10)


def test_window_can_exceed_24_hours():
    passes = pd.DataFrame({
        "trip_id": ["a"], "stop_id": ["P1"], "run_start_s": [90000.0], "pass_s": [90000.0],
    })
    assert len(passes_in_window(passes, 86400, 93600)) == 1


def test_stop_departure_counts_dedupes_repeated_runs():
    passes = pd.DataFrame({
        "trip_id": ["a", "a", "b"], "stop_id": ["P1", "P1", "P1"],
        "run_start_s": [100.0, 100.0, 200.0], "pass_s": [100.0, 100.0, 200.0],
    })
    assert stop_departure_counts(passes)["P1"] == 2


def test_sector_departures_count_a_run_once_across_nearby_stops():
    passes = pd.DataFrame({
        "trip_id": ["a", "a", "b"], "stop_id": ["P1", "P2", "P2"],
        "run_start_s": [100.0, 100.0, 200.0], "pass_s": [100.0, 160.0, 260.0],
    })
    pairs = pd.DataFrame({"sector_id": ["SYN_A", "SYN_A"], "stop_id": ["P1", "P2"]})
    result = sector_departures(passes, pairs)
    assert result["SYN_A"] == 2  # run "a" serves two stops of the sector but counts once


def test_sector_without_nearby_stops_is_absent_not_invented():
    passes = pd.DataFrame({"trip_id": ["a"], "stop_id": ["P1"], "run_start_s": [1.0], "pass_s": [1.0]})
    pairs = pd.DataFrame({"sector_id": ["SYN_A"], "stop_id": ["P9"]})
    assert "SYN_A" not in sector_departures(passes, pairs).index
