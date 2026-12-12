import os
import json
import asyncio
from typing import Literal, AsyncGenerator

from pydantic import BaseModel, field_validator
from fastapi import FastAPI, Depends, Request, JSONResponse
from fastapi.exceptions import RequestValidationError
from dotenv import load_dotenv


from core.model_loader import BaseModelPredictor
from core.model_loader import ThePredictor

load_dotenv()



app = FastAPI(title="Predict and Repair", version="1.0.0")




# Pydantic Request Schema
class UserRequest(BaseModel):

    """
    Takes in a string response of 'Y' or 'N' to trigger the modela 
    """
    UserResponse: Literal["Y", "N"]

    @field_validator("UserResponse", mode="before")
    @classmethod
    def normalize_case(cls, value: str) -> str:
        if isinstance(value, str):
            return value.strip().upper()
        return value



# Error Message for Invalid Inputs
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"message": "Try again, enter Y/N"},
    )




# Pydantic Response Schema
class UserReceives(BaseModel):
    churn_status: str # 1 is yes, 0 is no
    model_version: str
    # agent_report: str



# Endpoints





def get_predictor() -> BaseModelPredictor:
    return ThePredictor() # Remember to change this
    # changed when the agent reports a new model is created (i.e. a new sbclass has been instantiated)
    # BasePredictor is just a type hint 


"""    

@app.post("/home")
# Presents the input box asking if a user wants to see a prediction and leads into predict endpoint
# 'Will this next customer be churned?'



@app.post("/predict")


def predict(
    payload: PredictionRequest,
    predictor: BaseModelPredictor = Depends(get_predictor),
):
    return predictor.predict(...)




@app.post("/report")
# Returns the latest agent report 

"""

@app.get("/health")
def health_check(predictor: BaseModelPredictor = Depends(get_predictor)):
    return {"status": "healthy", "loaded_model_version": predictor.version}



