from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)
from django.http import HttpResponse

from .forms import ReportForm
from .models import Report
from .pdf_generator import generate_report_pdf

# Create your views here.

def home(request):
    reports = Report.objects.order_by('-created_at')[:10]
    return render(request, "reports/home.html", {"reports": reports})

def report_list(request):
    reports = Report.objects.order_by('-created_at')
    return render(request, "reports/report_list.html", {"reports": reports})

def create_report(request):
    if request.method == "POST":
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save()
            return redirect("report_detail", report_id=report.id)
    else:
        form = ReportForm()
    return render(request, "reports/create_report.html", {"form": form})


def report_detail(request, report_id):
    report = get_object_or_404(Report, id=report_id)
    word_count = report.word_count()

    return render(
        request,
        "reports/report_detail.html",
        {
            "report": report,
            "word_count": word_count,
        }
    )


def report_pdf(request, report_id):
    report = get_object_or_404(Report, id=report_id)
    pdf_bytes = generate_report_pdf(report)
    response = HttpResponse(pdf_bytes, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{report.title}.pdf"'
    return response


