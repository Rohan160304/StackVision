from pydantic import BaseModel


class TechnologySummary(BaseModel):
    name: str
    count: int