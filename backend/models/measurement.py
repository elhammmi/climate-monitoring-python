from typing import Literal, Self
from pydantic import (
    BaseModel,
    Field,
    FiniteFloat,
    AwareDatetime,
    field_validator,
    model_validator
)


class Measurement(BaseModel):

    deviceId: str = Field(
        min_length=1,
        max_length=64,
        pattern=r"\S"
    )

    type: Literal["temperature", "humidity", "pressure"]

    location: Literal["outside", "inside"]

    value: FiniteFloat = Field(strict=True)

    unit: Literal["°C", "%", "hPa"]

    timestamp: AwareDatetime

    @field_validator("timestamp", mode="before")
    @classmethod
    def validate_timestamp(cls, value):

        if not isinstance(value, str):
            raise ValueError("Timestamp must be a datetime string.")

        return value.replace(" +", "+").replace(" -", "-")

    @model_validator(mode="after")
    def validate_measurement(self) -> Self:

        if self.type == "temperature":

            if self.unit != "°C":
                raise ValueError("Temperature unit must be '°C'.")

            if self.location == "inside" and self.value < 0:
                raise ValueError(
                    "Inside temperature cannot be negative."
                )

        elif self.type == "humidity":

            if self.location != "inside":
                raise ValueError("Humidity location must be inside.")

            if self.unit != "%":
                raise ValueError("Humidity unit must be '%'.")

            if not 0 <= self.value <= 100:
                raise ValueError(
                    "Humidity must be between 0 and 100."
                )

        elif self.type == "pressure":

            if self.location != "inside":
                raise ValueError("Pressure location must be inside.")

            if self.unit != "hPa":
                raise ValueError("Pressure unit must be 'hPa'.")

        return self