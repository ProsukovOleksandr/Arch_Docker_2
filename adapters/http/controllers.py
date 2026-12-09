
from uuid import UUID

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field

from config.dependencies import get_use_cases


router = APIRouter()


class CreateOrderRequest(BaseModel):
    sku: str = Field(min_length=1, max_length=100)
    qty: int = Field(gt=0)


class OrderResponse(BaseModel):
    id: str
    sku: str
    qty: int


class CreateOrderResponse(BaseModel):
    id: str


@router.post(
    "/orders",
    response_model=CreateOrderResponse,
    status_code=status.HTTP_201_CREATED
)
def create_order(request: CreateOrderRequest):
    create_order_use_case, _ = get_use_cases()

    try:
        order_id = create_order_use_case.execute(
            sku=request.sku,
            qty=request.qty
        )
        return {"id": str(order_id)}

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )


@router.get(
    "/orders/{order_id}",
    response_model=OrderResponse
)
def get_order(order_id: UUID):
    _, get_order_use_case = get_use_cases()

    order = get_order_use_case.execute(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return {
        "id": str(order.id),
        "sku": order.sku,
        "qty": order.qty
    }
