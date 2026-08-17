from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.create_report, name="create_report"),
    path("list/", views.report_list, name="report_list"),
    path("<int:report_id>/", views.report_detail, name="report_detail"),
    path("<int:report_id>/pdf/", views.report_pdf, name="report_pdf"),
]