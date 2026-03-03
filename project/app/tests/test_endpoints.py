import pytest
from project.app.utils.external_api import exchange_currency
import project.app.utils.external_api as currency_mod

@pytest.mark.asyncio
async def test_list_ok(client, mock_fetch_ok):
    response = await client.get("/currency/list")
    data = response.json()
    assert response.status_code == 200
    assert data['EUR'] == 'euro'

@pytest.mark.asyncio
async def test_get_currency_by_code(client, monkeypatch):
    async def fake_get_currency(code: str):
        return {
                "code": 'EUR',
                "name": 'euro',
                "rate": '25',
                "country": '-',
                "quantity": '1',
            }

    monkeypatch.setattr(
        "project.app.api.endpoints.currency.get_currency",
        fake_get_currency
    )

    response = await client.get("/currency/EUR")
    assert response.status_code == 200
    assert {
                "code": 'EUR',
                "name": 'euro',
                "rate": '25',
                "country": '-',
                "quantity": '1',
            } == response.json()

@pytest.mark.parametrize(
    "code, rate, quantity",
    (
        ('EUR', '25.0', '1'),
        ('USD', '20.0', '1'),
    )
)
@pytest.mark.asyncio
async def test_exchange_currency_calculation(monkeypatch, code: str, rate: float, quantity: int):
    async def fake_get_currency(c: str):
        return {"code": c, "rate": rate, "quantity": quantity}

    monkeypatch.setattr(currency_mod, "get_currency", fake_get_currency)

    result = await currency_mod.exchange_currency(code, 100)

    rate = float(rate)
    quantity = int(quantity)

    assert result["from"] == "CZK"
    assert result["to"] == code
    assert result["amount_czk"] == 100.0
    assert result["rate_czk_for_quantity"] == rate
    assert result["quantity"] == quantity
    assert result["result"] == 100 / rate * quantity

