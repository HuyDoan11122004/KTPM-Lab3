"""Unit test ParkingLot (REQ-06 đến REQ-12 và kiểm loại xe của REQ-04)."""

from datetime import datetime, timedelta

import pytest

from parking_app import ParkingLot

PLATE = "59A-12345"
OTHER = "51B-54321"
TIME_IN = datetime(2026, 3, 1, 8)
LATER = TIME_IN + timedelta(minutes=30)


class ParkingCase:
    """Mỗi test nhận một ParkingLot mới."""

    capacity = 2

    def setup_method(self):
        self.lot = ParkingLot(self.capacity)

    def teardown_method(self):
        del self.lot

    def snapshot(self):
        return {
            "capacity": self.lot.capacity,
            "occupied": self.lot.occupied,
            "inside": self.lot.inside.copy(),
            "debts": self.lot.debts.copy(),
            "blacklist": self.lot.blacklist.copy(),
            "revenue": self.lot.revenue,
        }


class TestReq04CheckInVehicle(ParkingCase):
    capacity = 1

    def test_negative_invalid_vehicle_takes_precedence_over_full_and_duplicate(self):
        self.lot.check_in(PLATE, "CAR", TIME_IN)
        before = self.snapshot()

        with pytest.raises(ValueError, match="^INVALID_VEHICLE$"):
            self.lot.check_in(PLATE, "TRUCK", TIME_IN)

        assert self.snapshot() == before


class TestReq06EntryRules(ParkingCase):
    def test_positive_valid_plate_without_debt_can_enter(self):
        plate = PLATE

        allowed = self.lot.can_enter(plate)

        assert allowed

    def test_negative_lowercase_plate_cannot_enter(self):
        plate = "59a-12345"

        allowed = self.lot.can_enter(plate)

        assert not allowed

    def test_negative_blacklisted_plate_cannot_enter(self):
        self.lot.blacklist.add(PLATE)

        allowed = self.lot.can_enter(PLATE)

        assert not allowed

    def test_negative_eligibility_takes_precedence_over_all_other_checks(self):
        self.lot.check_in(PLATE, "CAR", TIME_IN)
        self.lot.check_in(OTHER, "MOTORBIKE", TIME_IN)
        self.lot.blacklist.add(PLATE)
        before = self.snapshot()

        with pytest.raises(ValueError, match="^NOT_ALLOWED$"):
            self.lot.check_in(PLATE, "TRUCK", TIME_IN)

        assert self.snapshot() == before

    @pytest.mark.parametrize("debt, allowed", [(99_999, True), (100_000, False), (100_001, False)])
    def test_edge_can_enter_requires_debt_strictly_below_limit(self, debt, allowed):
        self.lot.debts[PLATE] = debt

        result = self.lot.can_enter(PLATE)

        assert result == allowed

    def test_edge_check_in_rejects_debt_at_limit_without_changing_state(self):
        self.lot.debts[PLATE] = 100_000
        before = self.snapshot()

        with pytest.raises(ValueError, match="^NOT_ALLOWED$"):
            self.lot.check_in(PLATE, "CAR", TIME_IN)

        assert self.snapshot() == before


class TestReq07SuccessfulCheckIn(ParkingCase):
    def test_positive_check_in_records_vehicle_and_increases_occupied(self):
        expected = self.snapshot() | {
            "occupied": 1, "inside": {PLATE: ("MOTORBIKE", TIME_IN)}
        }

        self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)

        assert self.snapshot() == expected

    def test_negative_rejected_plate_is_neither_recorded_nor_counted(self):
        plate = "59a-12345"
        before = self.snapshot()

        with pytest.raises(ValueError, match="^NOT_ALLOWED$"):
            self.lot.check_in(plate, "MOTORBIKE", TIME_IN)

        assert self.snapshot() == before

    def test_edge_one_free_space_accepts_car_and_keeps_first_vehicle(self):
        self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)
        time_in = TIME_IN + timedelta(minutes=1)
        expected = self.snapshot() | {
            "occupied": 2,
            "inside": {PLATE: ("MOTORBIKE", TIME_IN), OTHER: ("CAR", time_in)},
        }

        self.lot.check_in(OTHER, "CAR", time_in)

        assert self.snapshot() == expected


class TestReq08FullLot(ParkingCase):
    capacity = 1

    def setup_method(self):
        super().setup_method()
        self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)

    def test_positive_vacated_space_can_be_used_by_another_vehicle(self):
        self.lot.check_out(PLATE, LATER)
        expected = self.snapshot() | {
            "occupied": 1, "inside": {OTHER: ("CAR", LATER)}, "revenue": 5_000
        }

        self.lot.check_in(OTHER, "CAR", LATER)

        assert self.snapshot() == expected

    def test_negative_full_lot_rejects_new_plate_and_keeps_state(self):
        before = self.snapshot()

        with pytest.raises(ValueError, match="^LOT_FULL$"):
            self.lot.check_in(OTHER, "CAR", TIME_IN)

        assert self.snapshot() == before

    def test_edge_full_lot_takes_precedence_over_duplicate_and_keeps_state(self):
        before = self.snapshot()

        with pytest.raises(ValueError, match="^LOT_FULL$"):
            self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)

        assert self.snapshot() == before


class TestReq09DuplicateCheckIn(ParkingCase):
    def setup_method(self):
        super().setup_method()
        self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)

    def test_positive_plate_can_check_in_again_after_leaving(self):
        self.lot.check_out(PLATE, LATER)
        expected = self.snapshot() | {
            "occupied": 1, "inside": {PLATE: ("CAR", LATER)}, "revenue": 5_000
        }

        self.lot.check_in(PLATE, "CAR", LATER)

        assert self.snapshot() == expected

    def test_negative_duplicate_raises_already_inside(self):
        retry_time = TIME_IN + timedelta(minutes=1)

        with pytest.raises(ValueError, match="^ALREADY_INSIDE$"):
            self.lot.check_in(PLATE, "CAR", retry_time)

    def test_edge_duplicate_keeps_occupied_and_state_with_one_space_left(self):
        retry_time = TIME_IN + timedelta(minutes=1)
        before = self.snapshot()

        with pytest.raises(ValueError, match="^ALREADY_INSIDE$"):
            self.lot.check_in(PLATE, "CAR", retry_time)

        assert self.lot.occupied == 1
        assert self.snapshot() == before


class TestReq10SuccessfulCheckOut(ParkingCase):
    def setup_method(self):
        super().setup_method()
        self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)

    def test_positive_exit_charges_fee_and_removes_only_departing_vehicle(self):
        self.lot.check_in(OTHER, "CAR", TIME_IN)
        expected = self.snapshot() | {
            "occupied": 1, "inside": {OTHER: ("CAR", TIME_IN)}, "revenue": 5_000
        }

        fee = self.lot.check_out(PLATE, LATER)

        assert fee == 5_000
        assert self.snapshot() == expected

    def test_positive_revenue_accumulates_after_two_paid_exits(self):
        self.lot.check_in(OTHER, "CAR", TIME_IN)
        self.lot.check_out(OTHER, LATER)
        expected = self.snapshot() | {"occupied": 0, "inside": {}, "revenue": 25_000}

        fee = self.lot.check_out(PLATE, LATER)

        assert fee == 5_000
        assert self.snapshot() == expected

    def test_negative_earlier_exit_time_keeps_vehicle_and_revenue(self):
        time_out = TIME_IN - timedelta(seconds=1)
        before = self.snapshot()

        with pytest.raises(ValueError, match="^INVALID_TIME$"):
            self.lot.check_out(PLATE, time_out)

        assert self.snapshot() == before

    def test_edge_exit_after_exactly_four_hours_stays_in_motorbike_package(self):
        time_out = TIME_IN + timedelta(hours=4)
        expected = self.snapshot() | {"occupied": 0, "inside": {}, "revenue": 5_000}

        fee = self.lot.check_out(PLATE, time_out)

        assert fee == 5_000
        assert self.snapshot() == expected


class TestReq11AbsentPlateCheckOut(ParkingCase):
    def test_positive_present_plate_can_leave(self):
        self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)
        time_out = TIME_IN + timedelta(minutes=45)
        expected = self.snapshot() | {"occupied": 0, "inside": {}, "revenue": 5_000}

        fee = self.lot.check_out(PLATE, time_out)

        assert fee == 5_000
        assert self.snapshot() == expected

    @pytest.mark.parametrize("other_inside", [False, True], ids=["empty", "another-plate"])
    def test_negative_absent_plate_raises_even_when_other_vehicle_is_present(self, other_inside):
        if other_inside:
            self.lot.check_in(OTHER, "CAR", TIME_IN)
        before = self.snapshot()

        with pytest.raises(ValueError, match="^NOT_INSIDE$"):
            self.lot.check_out(PLATE, LATER)

        assert self.snapshot() == before

    def test_edge_second_exit_at_same_time_does_not_double_charge(self):
        self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)
        self.lot.check_out(PLATE, LATER)
        before = self.snapshot()

        with pytest.raises(ValueError, match="^NOT_INSIDE$"):
            self.lot.check_out(PLATE, LATER)

        assert self.lot.revenue == 5_000
        assert self.snapshot() == before


class TestReq12LostTicket(ParkingCase):
    def test_positive_lost_ticket_adds_surcharge_to_fee_and_prior_revenue(self):
        self.lot.check_in(OTHER, "CAR", TIME_IN)
        self.lot.check_out(OTHER, LATER)
        self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)
        expected = self.snapshot() | {"occupied": 0, "inside": {}, "revenue": 75_000}

        fee = self.lot.check_out(PLATE, LATER, lost_ticket=True)

        assert fee == 55_000
        assert self.snapshot() == expected

    def test_positive_lost_ticket_surcharge_is_added_to_capped_car_fee(self):
        time_in = TIME_IN.replace(hour=0)
        self.lot.check_in(PLATE, "CAR", time_in)
        time_out = time_in + timedelta(hours=21, minutes=15)
        expected = self.snapshot() | {"occupied": 0, "inside": {}, "revenue": 250_000}

        fee = self.lot.check_out(PLATE, time_out, lost_ticket=True)

        assert fee == 250_000
        assert self.snapshot() == expected

    def test_negative_lost_ticket_on_absent_plate_does_not_charge(self):
        before = self.snapshot()

        with pytest.raises(ValueError, match="^NOT_INSIDE$"):
            self.lot.check_out(PLATE, LATER, lost_ticket=True)

        assert self.snapshot() == before

    def test_edge_lost_ticket_at_zero_duration_charges_minimum_and_surcharge(self):
        self.lot.check_in(PLATE, "MOTORBIKE", TIME_IN)
        expected = self.snapshot() | {"occupied": 0, "inside": {}, "revenue": 55_000}

        fee = self.lot.check_out(PLATE, TIME_IN, lost_ticket=True)

        assert fee == 55_000
        assert self.snapshot() == expected
