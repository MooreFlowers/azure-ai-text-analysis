import os
from dotenv import load_dotenv

# Load the enviroment variables 
load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment_name = os.getenv("MODEL_DEPLOYMENT_NAME")
api_key = os.getenv("API_KEY")

print(endpoint)