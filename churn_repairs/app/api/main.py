import os
import json
import asyncio

from typing import AsyncGenerator

from fastapi import FastAPI, Depends, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from dotenv import load_dotenv


from app.core.model_loader import BaseModelPredictor, ThePredictor
from app.core.schemas import UserRequest



load_dotenv()




app = FastAPI(title="Predict and Repair", version="1.0.0")

"""

The /predict endpoint depends on BaseModelPredictor (as a typehint),
not ThePredictor directly, via FastAPI's Depends(). The concrete model
(ThePredictor) is created once at startup and handed out through the
dependency, so swapping in a different BaseModelPredictor implementation
(e.g. for tests) only means overriding this one dependency.
"""



# Error Message for Invalid Inputs
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"message": "Try again, enter Y/N"},
    )



def get_predictor(request: Request) -> BaseModelPredictor:
    predictor = ThePredictor() #  changed when the agent reports a new model is created
    return predictor
    # (i.e. a new subclass has been instantiated)
    # BasePredictor is just a type hint 






# Endpoints



@app.post("/predict")
def predict(
    request: UserRequest,
    predictor: BaseModelPredictor = Depends(get_predictor),
) -> dict:
    if request.answer == "N":
        return {"message": "User decided to terminate prediction."}
    else:
        churn_percentage = predictor.pred()
        return {"churn_percentage": churn_percentage}





@app.get("/health")
def health_check(predictor: BaseModelPredictor = Depends(get_predictor)) -> dict:
    return {
        "model_name": predictor.model_name,
        "model_loaded": predictor.is_loaded,
    }



"""   

@app.post("/report")
# Returns the latest agent report 

"""

