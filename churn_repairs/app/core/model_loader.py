from abc import ABC, abstractmethod    #creating an abstract class to connect to the FastAPI endpoints to create easy modularity and swapping

"""
The classes will gain further attributes and better define dmethods as the project goes on
Typing, Logging and Pydantic schemas will also be added
"""

class BaseModelPredictor(ABC):
    
    """
    Connects to FastAPI for loading, predictions, and reports. Enables modularity
    """

    @abstractmethod
    def load(self):
        #loads the current (joblib) model
        pass

    @abstractmethod
    def pred(self):
        # makes predictions from the (created GAN distribution shift w/ target) data --> reported to the frontend
        pass

    @abstractmethod
    def evaluate(self):
        # checks the accuracy of the predictions using the target data from 'retrain.py' 
        pass

    @abstractmethod
    def reports(self):
        # reports accuracy of the predictions and the prediction result to the LLM agent
        pass



class ThePredictor(BaseModelPredictor):
    pass

# attribute will determine model version and ensure the particular model is found at path and hen loaded
# 'evaluate' method will take in the target and y_pred as arguments
# include model_path


