import re

from .serper_service import SerperService
from .ai_service import AIService


class CompetitorService:
    """
    Responsible for discovering and structuring competitor data.
    Combines:
    - Google Search (Serper)
    - AI reasoning (optional refinement)
    """

    # ---------------------------------------
    # MAIN FUNCTION
    # ---------------------------------------
    @staticmethod
    def get_competitors(company_name: str, website: str = None):
        """
        Returns clean competitor list:
        [
            {"name": "...", "website": "..."}
        ]
        """

        # Step 1: basic search results
        raw_results = SerperService.get_competitors(company_name)

        competitors = []

        for item in raw_results:
            name = CompetitorService.clean_name(item.get("name") or item.get("title", ""))
            link = item.get("link", "")

            if CompetitorService.is_valid(name, company_name):
                competitors.append({
                    "name": name,
                    "website": link
                })

        # Step 2: remove duplicates
        competitors = CompetitorService.deduplicate(competitors)

        # Step 3: AI enhancement (optional but powerful)
        try:
            ai_enriched = CompetitorService.ai_refine(company_name, competitors)

            if ai_enriched:
                return ai_enriched
        except Exception:
            pass

        return competitors

    # ---------------------------------------
    # AI REFINEMENT LAYER
    # ---------------------------------------
    @staticmethod
    def ai_refine(company_name: str, competitors: list):
        """
        Uses AI to refine competitor list into better structure
        """

        prompt = f"""
You are a market research analyst.

Company: {company_name}

Raw competitors:
{competitors}

Task:
- Remove invalid entries
- Keep only real competitors
- Return STRICT JSON array

Format:
[
  {{"name": "", "website": ""}}
]
"""

        response = AIService.analyze_company(
            company_name,
            str(competitors),
            []
        )

        parsed = AIService.safe_json_parse(response)

        return parsed if parsed else None

    # ---------------------------------------
    # CLEAN NAME FUNCTION
    # ---------------------------------------
    @staticmethod
    def clean_name(name: str):
        """
        Removes junk text from competitor titles
        """

        if not name:
            return ""

        # remove extra spaces and special chars
        name = re.sub(r"\s+", " ", name)
        name = re.sub(r"[^a-zA-Z0-9 .&-]", "", name)

        return name.strip()

    # ---------------------------------------
    # VALIDATION FUNCTION
    # ---------------------------------------
    @staticmethod
    def is_valid(name: str, company_name: str):
        """
        Filters irrelevant results
        """

        if not name:
            return False

        name_lower = name.lower()
        company_lower = company_name.lower()

        # ignore same company
        if company_lower in name_lower:
            return False

        # ignore generic results
        blacklist = [
            "wiki", "overview", "news",
            "login", "support", "help",
            "about", "contact"
        ]

        for word in blacklist:
            if word in name_lower:
                return False

        return True

    # ---------------------------------------
    # REMOVE DUPLICATES
    # ---------------------------------------
    @staticmethod
    def deduplicate(competitors: list):
        """
        Removes duplicate competitor entries
        """

        seen = set()
        unique = []

        for c in competitors:
            key = c.get("name", "").lower()

            if key and key not in seen:
                seen.add(key)
                unique.append(c)

        return unique