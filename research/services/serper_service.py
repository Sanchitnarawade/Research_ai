import os
import requests


class SerperService:
    """
    Uses Serper.dev API to fetch:
    - Official website
    - Company description
    - Competitors
    - Public metadata
    """

    BASE_URL = "https://google.serper.dev/search"

    @staticmethod
    def search(query: str):
        """
        Generic Google search via Serper API
        """
        api_key = os.getenv("SERPER_API_KEY")

        headers = {
            "X-API-KEY": api_key,
            "Content-Type": "application/json"
        }

        payload = {
            "q": query
        }

        try:
            response = requests.post(
                SerperService.BASE_URL,
                headers=headers,
                json=payload,
                timeout=15
            )

            data = response.json()
            return data

        except Exception as e:
            return {
                "organic": [],
                "error": str(e)
            }

    # ---------------------------------------------------
    # GET OFFICIAL WEBSITE
    # ---------------------------------------------------
    @staticmethod
    def get_official_website(company_name: str):
        """
        Returns most likely official website of company
        """

        query = f"{company_name} official website"

        data = SerperService.search(query)

        for item in data.get("organic", []):
            link = item.get("link", "")

            if company_name.lower().replace(" ", "") in link.replace("https://", "").replace("www.", "").lower():
                return link

        # fallback → first result
        if data.get("organic"):
            return data["organic"][0].get("link")

        return None

    # ---------------------------------------------------
    # GET COMPANY BASIC INFO
    # ---------------------------------------------------
    @staticmethod
    def get_company_info(company_name: str):
        """
        Extracts:
        - Website
        - Description snippet
        - Possible location/phone (if available in search snippets)
        """

        query = f"{company_name} company overview about"

        data = SerperService.search(query)

        organic = data.get("organic", [])

        if not organic:
            return {
                "name": company_name,
                "website": None,
                "description": "No data found"
            }

        top = organic[0]

        return {
            "name": company_name,
            "website": SerperService.get_official_website(company_name),
            "description": top.get("snippet", ""),
            "source": top.get("link", "")
        }

    # ---------------------------------------------------
    # GET COMPETITORS
    # ---------------------------------------------------
    @staticmethod
    def get_competitors(company_name: str):
        """
        Returns list of competitors using Google search patterns
        """

        query = f"{company_name} competitors list alternatives"

        data = SerperService.search(query)

        competitors = []

        for item in data.get("organic", [])[:5]:

            title = item.get("title", "")

            # basic filtering to avoid junk
            if company_name.lower() not in title.lower():
                competitors.append({
                    "name": title,
                    "link": item.get("link", "")
                })

        return competitors

    # ---------------------------------------------------
    # MASTER FUNCTION (OPTIONAL)
    # ---------------------------------------------------
    @staticmethod
    def analyze_company(company_name: str):
        """
        One-call function used by ResearchService
        """

        return {
            "info": SerperService.get_company_info(company_name),
            "competitors": SerperService.get_competitors(company_name),
            "website": SerperService.get_official_website(company_name)
        }