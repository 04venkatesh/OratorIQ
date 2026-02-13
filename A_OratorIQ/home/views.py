from django.shortcuts import render



def home_view(request):
    """
    OratorIQ Landing Page
    """
    context = {
        "title": "OratorIQ — Master Every Interview",
        "tagline": "AI-Powered Communication & Interview Intelligence Platform"
    }
    return render(request, "home/index.html", context)
