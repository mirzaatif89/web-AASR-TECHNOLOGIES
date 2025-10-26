from django.urls import path
from .views import home, services, about, contact, portfolio, blog, team, careers


urlpatterns = [
    path("", home, name="home"),
    path("services/", services, name="services"),
    path("about/", about, name="about"),
    path("contact/", contact, name="contact"),
    path("portfolio/", portfolio, name="portfolio"),
    path("blog/", blog, name="blog"),
    path("team/", team, name="team"),
    path("careers/", careers, name="careers"),
]
