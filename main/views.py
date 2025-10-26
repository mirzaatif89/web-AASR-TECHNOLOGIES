from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail, BadHeaderError
from django.conf import settings

from .forms import ContactForm
from .models import SiteSetting, JobPosting


def home(request):
    settings_obj = SiteSetting.objects.first()
    return render(request, "main/index.html", {"site_settings": settings_obj})


def services(request):
    return render(request, "main/services.html")


def about(request):
    return render(request, "main/about.html")


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            subject = form.cleaned_data["subject"] or "Website Inquiry"
            message = form.cleaned_data["message"]
            full_message = f"From: {name} <{email}>\n\n{message}"
            try:
                send_mail(
                    subject=subject,
                    message=full_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.DEFAULT_FROM_EMAIL],
                    fail_silently=True,
                )
                messages.success(request, "Thanks! Your message has been sent.")
                return redirect("contact")
            except BadHeaderError:
                messages.error(request, "Invalid header found. Please try again.")
    else:
        form = ContactForm()

    return render(request, "main/contact.html", {"form": form})


def portfolio(request):
    return render(request, "main/portfolio.html")


def blog(request):
    return render(request, "main/blog.html")


def team(request):
    return render(request, "main/team.html")


def careers(request):
    jobs = JobPosting.objects.filter(is_active=True)
    return render(request, "main/careers.html", {"jobs": jobs})
