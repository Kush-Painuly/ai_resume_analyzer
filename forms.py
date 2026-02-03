from django import forms

class ResumeUploadForm(forms.Form):
    resume = forms.FileField()
    job_description = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 6}),
        label="What's your job description?"
    )