from abc import ABC, abstractmethod    #creating an abstract class to connect to the FastAPI endpoints to create easy modularity and swapping
import joblib

"""
The classes will gain further attributes and better define dmethods as the project goes on
Typing, Logging and Pydantic schemas will also be added
"""

class BaseModelPredictor(ABC):
    
    """
    Connects to FastAPI for loading, predictions, and reports. Enables modularity
    """

    @abstractmethod
    def pred(self):
        raise NotImplementedError



    @property
    @abstractmethod
    def is_loaded(self) -> bool:
        """Whether the model has been successfully loaded."""
        raise NotImplementedError

    @property
    @abstractmethod
    def model_name(self) -> str:
        """Human-readable identifier for the loaded model."""
        raise NotImplementedError

"""
        # checks the accuracy of the predictions using the target data from 'retrain.py' 
        pass

    @abstractmethod
    def reports(self):
        # reports accuracy of the predictions and the prediction result to the LLM agent
        pass
"""



class ThePredictor(BaseModelPredictor):
    def pred(self):
        #loads the current (joblib) model
        model = joblib.load('churn_repairs/artifacts/model_v1.joblib')
        X = ("churn_repairs/churn_data/output.csv")

        # makes predictions from the (created GAN distribution shift w/ target) data --> reported to the frontend
        predictions = model.predict(X) #test data right now
        churn_percentage = (predictions.count(1) / len(predictions)) * 100
        return churn_percentage


    @property
    def is_loaded(self) -> bool:
        return self._model is not None

    @property
    def model_name(self) -> str:
        return self._model_name

    
# attribute will determine model version and ensure the particular model is found at path and then loaded (Error Reporting)
# 'evaluate' method will take in the target and y_pred as arguments
# include model_path


