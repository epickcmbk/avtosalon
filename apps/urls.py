from django.urls import path
from .views import home_page, autosalon_page, car_page
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("", home_page, name="home"),
    path("autosalon/<slug:slug>/", autosalon_page, name="autosalon"),
    path("car/<int:pk>/", car_page, name="car"),
]

