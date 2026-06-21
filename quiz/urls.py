from django.urls import path
from . import views

urlpatterns = [

    path(
        "<int:week_id>/quiz/",
        views.quiz,
        name="quiz"
    ),

    path("download-pdf/",
    views.download_pdf,
    name="download_pdf")

]