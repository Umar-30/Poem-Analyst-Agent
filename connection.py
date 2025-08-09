import os
from dotenv import load_dotenv
from agents import OpenAIChatCompletionsModel,RunConfig,AsyncOpenAI

# Load environment variables from .env file
load_dotenv()

gimini_api_key = os.getenv("GEMINI_API_KEY")

# Check if the GEMINI_API_KEY is set
if  not gimini_api_key :
    raise ValueError("GEMINI_API_KEY is not set in the .env  file.")


external_client = AsyncOpenAI(
    api_key=gimini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model = model,
    model_provider=external_client,
    tracing_disabled=True
)
