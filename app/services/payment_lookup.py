"""To'lov buyurtmasini maxfiy token bo'yicha topish.

Raqamli ID qabul qilinmaydi: /pay/1, /pay/2 ... ni terib chiqib begona
buyurtmani ochish (va demo rejimida to'langan deb belgilash) mumkin bo'lardi.
"""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.payment import PaymentOrder

TOKEN_MIN_LEN = 20


async def get_order_by_ref(db: AsyncSession, ref: str) -> PaymentOrder | None:
    if len(ref) < TOKEN_MIN_LEN:
        return None
    r = await db.execute(select(PaymentOrder).where(PaymentOrder.access_token == ref))
    return r.scalar_one_or_none()
