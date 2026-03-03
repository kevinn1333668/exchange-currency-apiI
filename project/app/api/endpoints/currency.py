from fastapi import APIRouter, Depends, status, Path
from typing import Annotated

from project.app.api.schemas.schemas import ResponseUser, ExchangeCurrency
from project.app.core.logging_config import get_logger
from project.app.utils import *
from project.app.core.security import get_user


router = APIRouter(prefix="/currency", tags=["currency"])
logger = get_logger()

@router.get('/exchange/{code}', status_code=status.HTTP_200_OK)
async def exchange_currencies(user: Annotated[ResponseUser, Depends(get_user)], code: Annotated[str, Path(pattern=r"^[A-Za-z]{3}$")], params: ExchangeCurrency = Depends()):
    exchange_info = await exchange_currency(code, params.value)

    logger.info("{} exchanged currency {} ({})", user.username, exchange_info["result"], exchange_info["to"])

    return exchange_info

@router.get("/exchange", status_code=status.HTTP_200_OK)
async def get_currencies(user: Annotated[ResponseUser, Depends(get_user)]):
    currency_data = await fetch_currency_data()
    return currency_data

@router.get("/list", status_code=status.HTTP_200_OK)
async def get_currency_list(user: Annotated[ResponseUser, Depends(get_user)]):
    currency_data = await fetch_currency_data()
    result = {}
    for currency in currency_data:
        result[currency["code"]] = currency["name"]

    return result

@router.get("/{code}", status_code=status.HTTP_200_OK)
async def get_currency_by_code(user: Annotated[ResponseUser, Depends(get_user)], code: Annotated[str, Path(pattern=r"^[A-Za-z]{3}$")]):
    currency = await get_currency(code)
    return currency

