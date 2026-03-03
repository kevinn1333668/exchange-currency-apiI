import os
from fastapi import HTTPException
import httpx
import xml.etree.ElementTree as ET
from dotenv import load_dotenv
from starlette import status

load_dotenv()

API_URL = os.getenv("API_URL")

def parse_currency_data(radek) -> dict:
    return {
        "code": radek.get('kod'),
        "name": radek.get('mena'),
        "rate": radek.get('kurz'),
        "country": radek.get('zeme'),
        "quantity": radek.get('mnozstvi'),
    }

async def fetch_currency_data():
    async with httpx.AsyncClient(timeout=10) as client:
        try:
            response = await client.get(API_URL)
            response.raise_for_status()
        except httpx.HTTPStatusError as err:
            raise HTTPException(
                status_code=err.response.status_code,
                detail='Error while fetching currency data')
        except httpx.RequestError:
            raise HTTPException(
                status_code=500,
                detail="Error connecting to API"
            )

    try:
        root = ET.fromstring(response.text)
    except ET.ParseError:
        raise HTTPException(status_code=500, detail="Error parsing xml")

    return [parse_currency_data(r) for r in root.findall(".//radek")]

async def get_currency(code: str):
    currency_data = await fetch_currency_data()
    wanted = code.upper()

    for currency in currency_data:
        if currency['code'] == wanted:
            return currency

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail='Currency not found'
    )

async def exchange_currency(code: str, value: float):
    currency = await get_currency(code)

    rate = float(currency['rate'].replace(',', '.'))
    quantity = int(currency['quantity'])
    digits_after_decimal_point = 3

    new_value = round(value / rate * quantity, digits_after_decimal_point)

    return {
        "from": "CZK",
        "to": code,
        "amount_czk": value,
        "rate_czk_for_quantity": rate,
        "quantity": quantity,
        "result": new_value
    }


