import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time


class CrawlerService:
    """
    Lightweight recursive crawler for company websites.
    Extracts meaningful content for AI analysis.
    """

    HEADERS = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    MAX_PAGES = 8          # prevent overload
    MAX_DEPTH = 2          # recursion limit
    TIME_DELAY = 0.5       # be polite to servers

    # ---------------------------------------
    # PUBLIC ENTRY POINT
    # ---------------------------------------
    @staticmethod
    def crawl(start_url: str):
        """
        Returns structured website content
        """

        if not start_url:
            return []

        visited = set()
        results = []

        CrawlerService._crawl_page(
            url=start_url,
            visited=visited,
            results=results,
            depth=0
        )

        return results

    # ---------------------------------------
    # INTERNAL RECURSIVE CRAWLER
    # ---------------------------------------
    @staticmethod
    def _crawl_page(url, visited, results, depth):

        if url in visited:
            return

        if depth > CrawlerService.MAX_DEPTH:
            return

        if len(results) >= CrawlerService.MAX_PAGES:
            return

        try:
            visited.add(url)

            response = requests.get(url, headers=CrawlerService.HEADERS, timeout=10)
            soup = BeautifulSoup(response.text, "lxml")

            # -----------------------------
            # REMOVE NOISE ELEMENTS
            # -----------------------------
            for tag in soup(["script", "style", "noscript"]):
                tag.decompose()

            text = soup.get_text(separator=" ", strip=True)

            # clean short/irrelevant pages
            if len(text) > 200:
                results.append({
                    "url": url,
                    "content": text[:5000]  # limit for AI safety
                })

            # -----------------------------
            # FIND INTERNAL LINKS
            # -----------------------------
            base_domain = urlparse(url).netloc

            links = soup.find_all("a", href=True)

            for link in links:

                next_url = urljoin(url, link["href"])

                # filter external links
                if urlparse(next_url).netloc != base_domain:
                    continue

                # skip junk pages
                if CrawlerService._is_valid_link(next_url):

                    time.sleep(CrawlerService.TIME_DELAY)

                    CrawlerService._crawl_page(
                        next_url,
                        visited,
                        results,
                        depth + 1
                    )

        except Exception:
            # ignore broken pages
            pass

    # ---------------------------------------
    # LINK FILTERING LOGIC
    # ---------------------------------------
    @staticmethod
    def _is_valid_link(url: str):

        blacklist_keywords = [
            "login", "signup", "register",
            "privacy", "terms", "cookie",
            "help", "support", "faq",
            "javascript:", "#"
        ]

        url_lower = url.lower()

        for word in blacklist_keywords:
            if word in url_lower:
                return False

        return True

    # ---------------------------------------
    # CLEAN SUMMARY FORMATTER
    # ---------------------------------------
    @staticmethod
    def summarize_pages(pages):
        """
        Converts raw crawl data into AI-friendly format
        """

        combined_text = ""

        for page in pages:
            combined_text += f"\n\nURL: {page['url']}\n"
            combined_text += page["content"]

        return combined_text[:20000]  # safe token limit