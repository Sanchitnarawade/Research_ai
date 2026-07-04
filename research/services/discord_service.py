import os
import requests
from dotenv import load_dotenv

load_dotenv()


class DiscordService:
    """
    Uploads the generated PDF report to a Discord channel
    using a Bot Token.
    """

    def __init__(self):
        self.token = os.getenv("DISCORD_TOKEN")
        self.channel_id = os.getenv("DISCORD_CHANNEL")

    def upload_pdf(self, pdf_path: str):
        """
        Upload PDF to Discord.

        Returns:
            {
                "success": bool,
                "message": str
            }
        """

        if not self.token:
            return {
                "success": False,
                "message": "Discord token not configured."
            }

        if not self.channel_id:
            return {
                "success": False,
                "message": "Discord channel ID not configured."
            }

        if not os.path.exists(pdf_path):
            return {
                "success": False,
                "message": f"PDF not found: {pdf_path}"
            }

        url = f"https://discord.com/api/v10/channels/{self.channel_id}/messages"

        headers = {
            "Authorization": f"Bot {self.token}"
        }

        data = {
            "content": "AI Company Research Report"
        }

        try:
            with open(pdf_path, "rb") as pdf:
                files = {
                    "file": pdf
                }

                response = requests.post(
                    url,
                    headers=headers,
                    data=data,
                    files=files,
                    timeout=60
                )

            if response.status_code in (200, 201):
                return {
                    "success": True,
                    "message": "PDF uploaded to Discord successfully."
                }

            return {
                "success": False,
                "message": response.text
            }

        except Exception as e:
            return {
                "success": False,
                "message": str(e)
            }