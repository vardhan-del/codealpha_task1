from django import forms
from .models import Report


class ReportForm(forms.ModelForm):

    class Meta:
        model = Report

        fields = [
            "student_name",
            "roll_number",
            "title",
            "topic",
            "content",
            "references",
        ]

        widgets = {
            "content": forms.Textarea(
                attrs={
                    "rows": 20,
                    "placeholder": "Write your research report here..."
                }
            ),

            "references": forms.Textarea(
                attrs={
                    "rows": 10,
                    "placeholder": "Enter your references..."
                }
            ),
        }

    def clean_content(self):
        content = self.cleaned_data.get("content", "")
        word_count = len(content.split())

        if word_count < 1500 or word_count > 2000:
            raise forms.ValidationError(
                "Content must be between 1500 and 2000 words."
            )

        return content