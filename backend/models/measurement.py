from typing import Literal
from pydantic import (
    BaseModel,
    Field,
    FiniteFloat,
)


class Measurement(BaseModel):

    deviceId: str = Field(pattern=r"\S")

    type: Literal["temperature", "humidity", "pressure"]

    location: Literal["outside", "inside"]

    value: FiniteFloat = Field(strict=True)

    unit: Literal["°C", "%", "hPa"]

    timestamp: str = Field(pattern=r"\S")
