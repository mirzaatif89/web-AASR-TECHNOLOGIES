from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="Your Name")
    email = forms.EmailField(label="Email")
    subject = forms.CharField(max_length=150, required=False, label="Subject")
    message = forms.CharField(widget=forms.Textarea(attrs={"rows": 5}), label="Message")

