from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    """
    Schema for the data coming into the model
    Model data triggered by a 'Y' response to the API
    """
    feature_1: float = Field(..., description="First numerical input feature")
    pass



class PredictionResponse(BaseModel):
    prediction: int
    # probability: float
    model_version: str



class AgentRequest(BaseModel):
   pass


class AgentResponse(BaseModel):
   pass