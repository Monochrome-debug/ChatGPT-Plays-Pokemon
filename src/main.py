import os
from pathlib import Path
from openai import OpenAI

openai_api_key = Path(os.environ["OPENAI_API_KEY_FILE"]).read_text().strip()

client = OpenAI(api_key=openai_api_key)

response = client.responses.create(
    model="gpt-6-luna",
    input="Hey, this is just a test message, in the future, \
        you will be playing pokemon with a higher intelligence level"
)

print(response.output_text)
