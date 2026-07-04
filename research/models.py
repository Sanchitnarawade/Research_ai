from django.db import models

# -----------------------------
# No database models required
# -----------------------------
# This project is service-driven (AI + APIs)
# So we keep models empty intentionally

class ResearchLog(models.Model):
    """
    OPTIONAL FUTURE USE ONLY
    Can be used if you later want to store research history
    """

    company_name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Research Log"
        verbose_name_plural = "Research Logs"

    def __str__(self):
        return self.company_name