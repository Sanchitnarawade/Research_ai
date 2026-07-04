import os
import requests
import json


class OpenRouterService:
    """
    Handles all AI interactions using OpenRouter API.
    Supports multiple models and structured JSON output.
    """

    BASE_URL = "https://openrouter.ai/api/v1/chat/completions"

    # ---------------------------------------
    # MAIN CALL FUNCTION
    # ---------------------------------------
    @staticmethod
    def generate_response(prompt: str, model: str = None):
        """
        Sends prompt to OpenRouter and returns AI response.
        """

        api_key = os.getenv("OPENROUTER_API_KEY")

        if not model:
            model = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o")

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are an expert AI business analyst. "
                        "Always return structured, clean, and useful information."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.3
        }

        try:
            response = requests.post(
                OpenRouterService.BASE_URL,
                headers=headers,
                data=json.dumps(payload),
                timeout=60
            )

            data = response.json()

            # Extract AI message
            return data["choices"][0]["message"]["content"]

        except Exception as e:
            return f"AI Error: {str(e)}"

    # ---------------------------------------
    # STRUCTURED COMPANY ANALYSIS PROMPT
    # ---------------------------------------
    @staticmethod
    def analyze_company(company_name: str, website_data: str, competitors: list):
        """
        Builds intelligent prompt for company analysis
        """

        prompt = f"""
You are a senior business intelligence analyst.

Analyze the following company:

Company Name: {company_name}

Website Data:
{website_data}

Competitors:
{competitors}

Return STRICT JSON in this format:

{{
  "company_name": "...",
  "summary": "...",
  "products": ["..."],
  "pain_points": ["..."],
  "competitors": ["..."],
  "market_position": "...",
  "insights": ["..."]
}}

Rules:
- Only return valid JSON
- No explanations
- No markdown
"""

        return OpenRouterService.generate_response(prompt)

    # ---------------------------------------
    # SIMPLE CHAT MODE (OPTIONAL)
    # ---------------------------------------
    @staticmethod
    def chat(prompt: str, model: str = None):
        """
        Simple AI chat interface (non-structured)
        """

        return OpenRouterService.generate_response(prompt, model)