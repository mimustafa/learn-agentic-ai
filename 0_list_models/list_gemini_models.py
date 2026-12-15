import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
model_names = [model.name for model in client.models.list()]
output_path = Path(__file__).with_name("gemini_models_list.md")
with output_path.open("w", encoding="utf-8") as output_file:
    for model_name in model_names:
        print(model_name, file=output_file)
