import pytest

from arcane_engineering.components import Junction, Wire


def test_junction_happy_path():
    """A 1-input, 1-output junction pulls energy in and passes it along."""
    junction = Junction(n_inputs=1, n_outputs=1)
    junction.previous_comp = [Wire(energy=1)]
    junction.next_comp = [Wire(energy=0)]

    junction.step()

    # the unit of input energy flows through to the single output
    assert junction.next_comp[0].energy == 1
    assert junction.energy == 0
    assert junction.previous_comp[0].energy  == 0


def test_junction_redistribution_overflows_output():
    """When some outputs are full, the leftover energy is dumped onto the
    remaining outputs without a capacity check, overflowing them."""
    # The constructor guard only permits a 1x1 junction, so build a valid one
    # and widen it to 3 outputs to reach the buggy redistribution path.
    junction = Junction(n_inputs=1, n_outputs=3)
    junction.previous_comp = [Wire(energy=4)]
    junction.next_comp = [Wire(energy=0), Wire(energy=2), Wire(energy=2)]

    junction.step()

    assert junction.next_comp[0].energy == 2
    assert junction.next_comp[1].energy == 2
    assert junction.next_comp[2].energy == 2
    # can't transfer more energy than outputs can receive
    assert junction.previous_comp[0].energy == 2


def test_junction_many_inputs():
    junction = Junction(n_inputs=3, n_outputs=2, max_energy=3)
    junction.previous_comp = [Wire(energy=1), Wire(energy=1), Wire(energy=1)]
    junction.next_comp = [Wire(energy=0), Wire(energy=0)]

    junction.step()

    assert junction.next_comp[0].energy == 1.5
    assert junction.next_comp[1].energy == 1.5
    assert junction.previous_comp[0].energy == 0


def test_low_max_caps_correctly():
    junction = Junction(n_inputs=3, n_outputs=2, max_energy=1)
    junction.previous_comp = [Wire(energy=1), Wire(energy=1), Wire(energy=1)]
    junction.next_comp = [Wire(energy=0), Wire(energy=0)]

    junction.step()

    assert junction.next_comp[0].energy == 0.5
    assert junction.next_comp[1].energy == 0.5
    assert junction.previous_comp[0].energy == pytest.approx(0.66, 0.1)
