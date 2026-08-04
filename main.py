import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
api_key = os.getenv("API_KEY")
deployment_name = os.getenv("MODEL_DEPLOYMENT_NAME")

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

message = client.responses.create(
    model=deployment_name,
    input="Hello! Please introduce yourself in one sentence."
)

print(message.output[1].content[0].text)