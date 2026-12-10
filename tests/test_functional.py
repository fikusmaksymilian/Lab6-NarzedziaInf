import pytest

from src.manager import Manager
from src.models import Parameters


def test_suma_rozliczen_najemcow():
    manager = Manager(Parameters())
    rozliczenie = manager.get_settlement('apart-polanka', 2025, 1)
    najemcy = manager.create_tenants_settlements(rozliczenie)
    suma = 0.0
    for n in najemcy:
        suma += n.total_due_pln
    assert suma == pytest.approx(rozliczenie.total_due_pln)
    assert suma == pytest.approx(910.0)
