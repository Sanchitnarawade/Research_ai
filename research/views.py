from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .services.research_service import ResearchService


# -----------------------------
# HOME PAGE (UI LOADER)
# -----------------------------
def home(request):
    return render(request, "research/home.html")


# -----------------------------
# SETTINGS PAGE
# -----------------------------
def settings_view(request):
    return render(request, "research/settings.html")


# -----------------------------
# MAIN AI RESEARCH API
# -----------------------------
@csrf_exempt
def research_api(request):
    """
    This is called from chat.js via AJAX.
    It triggers full AI pipeline.
    """

    if request.method == "POST":

        company = request.POST.get("company")

        if not company:
            return JsonResponse({
                "status": "error",
                "message": "Company name is required"
            })

        try:
            # -----------------------------
            # CORE AI PIPELINE TRIGGER
            # -----------------------------
            service = ResearchService()

            result = service.run(company)

            # result expected:
            # {
            #   name,
            #   website,
            #   phone,
            #   address,
            #   products,
            #   pain_points,
            #   competitors,
            #   pdf_url
            # }

            return JsonResponse({
                "status": "success",
                "data": result
            })

        except Exception as e:
            return JsonResponse({
                "status": "error",
                "message": str(e)
            })

    return JsonResponse({
        "status": "error",
        "message": "Only POST method allowed"
    })


# -----------------------------
# PDF DOWNLOAD ENDPOINT
# -----------------------------
def download_pdf(request, filename):
    """
    Serves generated PDF file
    """

    from django.http import FileResponse
    import os

    file_path = f"media/reports/{filename}"

    if os.path.exists(file_path):
        return FileResponse(open(file_path, "rb"), content_type="application/pdf")

    return JsonResponse({
        "status": "error",
        "message": "File not found"
    })