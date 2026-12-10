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


def test_dluznicy():
    manager = Manager(Parameters())
    assert manager.get_debtors('apart-polanka', 1, 2025) == []

    manager.transfers[0].amount_pln = 1000
    assert manager.get_debtors('apart-polanka', 1, 2025) == ['Jan Nowak']

    assert len(manager.get_debtors('apart-polanka', 2, 2025)) == 3
    assert manager.get_debtors('brak', 1, 2025) is None
