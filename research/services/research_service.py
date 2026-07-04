from datetime import datetime

from .serper_service import SerperService
from .crawler_service import CrawlerService
from .ai_service import AIService
from .competitor_service import CompetitorService
from .pdf_service import PDFService
from .discord_service import DiscordService


class ResearchService:
    """
    MAIN ORCHESTRATOR SERVICE

    Flow:
    1. Find company website (Serper)
    2. Crawl website content
    3. Extract competitors
    4. AI analysis
    5. Generate PDF
    6. Send to Discord
    7. Return structured response
    """

    # ---------------------------------------
    # MAIN ENTRY FUNCTION
    # ---------------------------------------
    def run(self, company_name: str):
        start_time = datetime.now()

        # -----------------------------
        # STEP 1: SERPER SEARCH
        # -----------------------------
        company_info = SerperService.get_company_info(company_name)

        website = company_info.get("website")

        # -----------------------------
        # STEP 2: WEBSITE CRAWLING
        # -----------------------------
        crawled_data = []

        if website:
            crawled_pages = CrawlerService.crawl(website)
            crawled_data = CrawlerService.summarize_pages(crawled_pages)

        # -----------------------------
        # STEP 3: COMPETITOR ANALYSIS
        # -----------------------------
        competitors = CompetitorService.get_competitors(
            company_name,
            website
        )

        # -----------------------------
        # STEP 4: AI ANALYSIS
        # -----------------------------
        ai_result = AIService.analyze_company(
            company_name,
            crawled_data,
            competitors
        )

        # -----------------------------
        # STEP 5: PDF GENERATION
        # -----------------------------
        pdf_path = PDFService.generate_report(
            company_name=company_name,
            data=ai_result,
            website=website,
            competitors=competitors
        )

        # -----------------------------
        # STEP 6: DISCORD UPLOAD
        # -----------------------------
        try:
            DiscordService.send_report(
                file_path=pdf_path,
                company_name=company_name
            )
        except Exception:
            pass  # never break flow if Discord fails

        # -----------------------------
        # FINAL RESPONSE (FOR UI)
        # -----------------------------
        end_time = datetime.now()
        duration = str(end_time - start_time)

        return {
            "status": "success",

            # Basic Info
            "name": company_name,
            "website": website,
            "phone": company_info.get("phone", "N/A"),
            "address": company_info.get("address", "N/A"),

            # AI Output
            "summary": ai_result.get("summary", ""),
            "products": ai_result.get("products", []),
            "pain_points": ai_result.get("pain_points", []),
            "market_position": ai_result.get("market_position", ""),
            "insights": ai_result.get("insights", []),

            # Competitors
            "competitors": competitors,

            # Output
            "pdf_url": pdf_path,

            # Meta info
            "processing_time": duration,
            "timestamp": datetime.now().isoformat()
        }