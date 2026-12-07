"""Unit test EduParking cho hàm thuần (REQ-01 đến REQ-05)."""

from datetime import datetime, timedelta

import pytest

from parking_app import is_valid_plate, occupancy_rate, parked_hours, parking_fee

TIME_IN = datetime(2026, 3, 1, 8)


class TestReq01Plate:
    @pytest.mark.parametrize("plate", ["59A-12345", "51B-54321"])
    def test_positive_plate_matches_format(self, plate):
        valid = is_valid_plate(plate)
        assert valid

    @pytest.mark.parametrize(
        "plate",
        ["", "59a-12345", "59A12345", "59A-1234", "59A-123456"],
        ids=["empty", "lowercase", "no-hyphen", "too-short", "too-long"],
    )
    def test_negative_malformed_plate_is_invalid(self, plate):
        valid = is_valid_plate(plate)
        assert not valid

    @pytest.mark.parametrize("plate", ["00A-00000", "99Z-99999"])
    def test_edge_endpoints_of_plate_character_ranges_are_valid(self, plate):
        valid = is_valid_plate(plate)
        assert valid


class TestReq02ParkedHours:
    @pytest.mark.parametrize("minutes, expected", [(30, 1), (90, 2)])
    def test_positive_partial_hour_rounds_up(self, minutes, expected):
        time_out = TIME_IN + timedelta(minutes=minutes)
        hours = parked_hours(TIME_IN, time_out)
        assert hours == expected

    @pytest.mark.parametrize("seconds", [60, 1])
    def test_negative_earlier_exit_raises_invalid_time(self, seconds):
        time_out = TIME_IN - timedelta(seconds=seconds)
        with pytest.raises(ValueError, match="^INVALID_TIME$"):
            parked_hours(TIME_IN, time_out)

    @pytest.mark.parametrize(
        "elapsed, expected",
        [
            (timedelta(0), 1),
            (timedelta(minutes=59, seconds=59), 1),
            (timedelta(hours=1), 1),
            (timedelta(hours=1, microseconds=1), 2),
            (timedelta(hours=2), 2),
        ],
        ids=["zero", "just-under-1h", "exactly-1h", "just-over-1h", "exactly-2h"],
    )
    def test_edge_around_whole_hours(self, elapsed, expected):
        time_out = TIME_IN + elapsed
        hours = parked_hours(TIME_IN, time_out)
        assert hours == expected


class TestReq03MotorbikeFee:
    @pytest.mark.parametrize("hours, expected", [(2, 5_000), (6, 9_000)])
    def test_positive_motorbike_fee_inside_and_beyond_package(self, hours, expected):
        vehicle = "MOTORBIKE"
        fee = parking_fee(vehicle, hours)
        assert fee == expected

    @pytest.mark.parametrize("hours", [-1, 0])
    def test_negative_motorbike_hours_below_one_raise(self, hours):
        vehicle = "MOTORBIKE"
        with pytest.raises(ValueError, match="^INVALID_HOURS$"):
            parking_fee(vehicle, hours)

    @pytest.mark.parametrize(
        "hours, expected",
        [(1, 5_000), (3, 5_000), (4, 5_000), (5, 7_000),
         (16, 29_000), (17, 30_000), (18, 30_000)],
    )
    def test_edge_motorbike_package_and_cap(self, hours, expected):
        vehicle = "MOTORBIKE"
        fee = parking_fee(vehicle, hours)
        assert fee == expected


class TestReq04CarFee:
    @pytest.mark.parametrize("hours, expected", [(6, 60_000), (10, 100_000)])
    def test_positive_car_fee_charges_for_extra_hours(self, hours, expected):
        vehicle = "CAR"
        fee = parking_fee(vehicle, hours)
        assert fee == expected

    def test_negative_unknown_vehicle_raises_in_fee_calculation(self):
        vehicle, hours = "TRUCK", 1
        with pytest.raises(ValueError, match="^INVALID_VEHICLE$"):
            parking_fee(vehicle, hours)

    @pytest.mark.parametrize(
        "hours, expected",
        [(1, 20_000), (2, 20_000), (3, 30_000),
         (19, 190_000), (20, 200_000), (21, 200_000)],
    )
    def test_edge_car_package_and_cap(self, hours, expected):
        vehicle = "CAR"
        fee = parking_fee(vehicle, hours)
        assert fee == expected


class TestReq05OccupancyRate:
    @pytest.mark.parametrize(
        "occupied, capacity, expected", [(1, 3, 33.333333), (3, 4, 75.0)]
    )
    def test_positive_occupancy_is_percentage(self, occupied, capacity, expected):
        rate = occupancy_rate(occupied, capacity)
        assert rate == pytest.approx(expected, rel=0, abs=1e-6)

    @pytest.mark.parametrize("capacity", [-1, 0])
    def test_negative_nonpositive_capacity_raises(self, capacity):
        occupied = 0
        with pytest.raises(ValueError, match="^INVALID_CAPACITY$"):
            occupancy_rate(occupied, capacity)

    @pytest.mark.parametrize("occupied, expected", [(0, 0), (3, 100)])
    def test_edge_empty_and_full_occupancy(self, occupied, expected):
        capacity = 3
        rate = occupancy_rate(occupied, capacity)
        assert rate == expected
