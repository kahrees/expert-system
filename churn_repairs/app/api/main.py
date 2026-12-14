import os
import json
import asyncio
from typing import Literal, AsyncGenerator

from pydantic import BaseModel, field_validator
from fastapi import FastAPI, Depends, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

import joblib
from abc import ABC, abstractmethod 


from core.model_loader import BaseModelPredictor
from core.model_loader import ThePredictor

load_dotenv()



app = FastAPI(title="Predict and Repair", version="1.0.0")




class BaseModelPredictor(ABC):
    
    """
    Connects to FastAPI for loading, predictions, and reports. Enables modularity
    """

    @abstractmethod
    def pred(self):
        pass

class ThePredictor(BaseModelPredictor):
    def pred(self):
        #loads the current (joblib) model
        model = joblib.load('churn_repairs/artifacts/model_v1.joblib')
        X = ("churn_repairs/churn_data/output.csv")

        # makes predictions from the (created GAN distribution shift w/ target) data --> reported to the frontend
        predictions = model.predict(X) #test data right now
        churn_percentage = (predictions.count(1) / len(predictions)) * 100
        return churn_percentage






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


 



@app.post("/predict")
async def predict(
    # payload: PredictionRequest, <-- to be used for validation when actually generating data
    predictor: BaseModelPredictor = Depends(get_predictor),
):
    return predictor.predict(...)


"""   

@app.post("/report")
# Returns the latest agent report 

"""

@app.get("/health")
def health_check(predictor: BaseModelPredictor = Depends(get_predictor)):
    return {"status": "healthy", "loaded_model_version": predictor.version}



