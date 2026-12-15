from pydantic import BaseModel, ConfigDict, Field


# What the admin sends to add or edit a service (no id)
class ServiceCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1)
    is_featured: bool = False


# What the API sends back (with the id)
class ServiceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    is_featured: bool