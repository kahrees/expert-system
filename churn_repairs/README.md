# Churn Prediction with Agentic Reporting
A simple customer churn model with simulated data that replicates a pipeline and an agentic add-on that reports on any anomalies. 
It is intended to teach me data pipelines, agentic programming, modular software and wired dependencies. 

Once a model's accuracy falls beneath a certain threshold, a new model is trained on the new incoming data. 



Start in the root directory and run
`uvicorn app.api.main:app --reload`


FastAPI app:
- GET  /health   -> reports which model version is loaded and whether it's ready
- POST /predict  -> if answer == 'Y', loads the model + preprocessed data
                     and returns the predicted churn percentage;
                     if answer == 'N', returns a termination message.

