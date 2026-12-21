import re
from django.conf import settings
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from . import data


def home(request):
    projects = [
        {**cat, "projects": [p for p in cat["projects"] if p.get("show", True)]}
        for cat in data.PROJECT_CATEGORIES
    ]
    ctx = {
        "profile": data.PROFILE,
        "socials": data.SOCIALS,
        "about": data.ABOUT,
        "stats": data.STATS,
        "timeline": data.TIMELINE,
        "categories": [c for c in projects if c["projects"]],
        "responsibilities": data.RESPONSIBILITIES,
        "skills": data.SKILLS,
        "qa_steps": data.QA_STEPS,
        "pm_steps": data.PM_STEPS,
        "goals": data.GOALS,
    }
    return render(request, "index.html", ctx)


@require_POST
def contact(request):
    name = request.POST.get("name", "").strip()[:100]
    email = request.POST.get("email", "").strip()[:200]
    message = request.POST.get("message", "").strip()[:4000]
    if request.POST.get("website"):  # honeypot
        return JsonResponse({"ok": True})
    if not name or not message or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        return JsonResponse({"ok": False, "error": "Please fill in your name, a valid email and a message."}, status=400)
    if not (settings.EMAIL_HOST and settings.CONTACT_TO):
        return JsonResponse({"ok": False, "fallback": True}, status=503)
    try:
        send_mail(
            f"Portfolio message from {name}",
            f"From: {name} <{email}>\n\n{message}",
            settings.DEFAULT_FROM_EMAIL,
            [settings.CONTACT_TO],
        )
    except Exception:
        return JsonResponse({"ok": False, "fallback": True}, status=502)
    return JsonResponse({"ok": True})
