from pydantic import BaseModel, Field, field_validator


# Pydantic Request Schema
class UserRequest(BaseModel):
    """
    Request body for POST /predict.

    `answer` must be 'Y' or 'N' (case-insensitive, surrounding whitespace
    is stripped). Anything else fails validation and FastAPI returns a
    422 response automatically.
    """

    answer: str

    @field_validator("answer")
    @classmethod
    def validate_answer(cls, value: str) -> str:
        normalized = value.strip().upper()
        if normalized not in {"Y", "N"}:
            raise ValueError("answer must be 'Y' or 'N'.")
        return normalized




# Pydantic Response Schema
class UserReceives(BaseModel):
    churn_percentage: float # 1 is yes, 0 is no
    model_version: str
    # agent_report: str




class PredictionRequest(BaseModel):
    """
    Schema for the data coming into the model 
    (when new distributio data is made, this ensures the data is accurate)
    Model data triggered by a 'Y' response to the API
    """
    feature_1: float = Field(..., description="First numerical input feature")
    pass





class AgentRequest(BaseModel):
   pass


class AgentResponse(BaseModel):
   pass