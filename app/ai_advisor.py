import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT")
api_key = os.getenv("AZURE_OPENAI_API_KEY")

# The endpoint should end with /openai/v1
endpoint = endpoint.replace("/api/projects/yusrachaudhary-2442", "/openai/v1")

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)


def get_ai_advice(scenario, oxygen, power, temperature):

    prompt = f"""
You are an AI assistant supporting astronauts during a simulated Mars mission.

Emergency Scenario:
{scenario}

Current Mission Status:
- Oxygen: {oxygen}%
- Power: {power}%
- Temperature: {temperature}°C

Provide:

1. Risk Assessment
2. Immediate Actions
3. Safety Considerations

Keep the response under 120 words.
"""

    try:

        response = client.responses.create(
            model=deployment_name,
            input=prompt,
        )

        return response.output_text

    except Exception as e:
        return f"Azure AI Foundry Error: {e}"