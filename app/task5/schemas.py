
from pydantic import BaseModel, Field, ConfigDict


# Base schema: Reject unexpected arguments
class StrictSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        strict=True
    )


# Schema 1: Downtime calculation
class DowntimeSchema(StrictSchema):

    hours: float = Field(ge=0)
    cost_per_hour: float = Field(ge=0)


# Schema 2: Repair cost estimation
class RepairCostSchema(StrictSchema):

    parts_cost: float = Field(ge=0)
    labor_cost: float = Field(ge=0)


# Schema 3: Maintenance summary
class SummarySchema(StrictSchema):

    report_text: str = Field(
        min_length=1,
        max_length=5000
    )
