import json
import re

from .openrouter_service import OpenRouterService


class AIService:
    """
    Middle layer between raw services and LLM.
    Responsible for:
    - prompt building
    - AI calling
    - JSON validation
    - safe parsing
    """

    # ---------------------------------------
    # MAIN ANALYSIS FUNCTION
    # ---------------------------------------
    @staticmethod
    def analyze_company(company_name: str, website_data: str, competitors: list):
        """
        Returns structured AI business report
        """

        raw_response = OpenRouterService.analyze_company(
            company_name,
            website_data,
            competitors
        )

        # Try to parse AI response safely
        parsed = AIService.safe_json_parse(raw_response)

        if parsed:
            return parsed

        # fallback if AI fails JSON format
        return {
            "company_name": company_name,
            "summary": raw_response,
            "products": [],
            "pain_points": [],
            "competitors": [],
            "market_position": "Unknown",
            "insights": []
        }

    # ---------------------------------------
    # SAFE JSON PARSER
    # ---------------------------------------
    @staticmethod
    def safe_json_parse(text: str):
        """
        Extracts JSON from AI response safely
        Handles cases where AI returns extra text
        """

        try:
            # Step 1: direct parse
            return json.loads(text)

        except Exception:
            pass

        try:
            # Step 2: extract JSON block using regex
            json_match = re.search(r"\{.*\}", text, re.DOTALL)

            if json_match:
                return json.loads(json_match.group())

        except Exception:
            pass

        return None

    # ---------------------------------------
    # PROMPT HELPER (OPTIONAL)
    # ---------------------------------------
    @staticmethod
    def build_prompt(company_name: str, website_data: str, competitors: list):
        """
        Centralized prompt builder (for future upgrades)
        """

        return f"""
You are a senior business intelligence AI.

Analyze the company deeply and return STRICT JSON ONLY.

Company: {company_name}

Website Data:
{website_data}

Competitors:
{competitors}

Output format:

{{
  "company_name": "",
  "summary": "",
  "products": [],
  "pain_points": [],
  "competitors": [],
  "market_position": "",
  "insights": []
}}

Rules:
- No markdown
- No explanation
- Only valid JSON
"""