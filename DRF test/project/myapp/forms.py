from django import forms

class OrgAdminForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField(required=False)
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)


class PracticeuserForm(forms.Form):
        name = forms.CharField()
        email = forms.EmailField(required=False)
        password = forms.CharField()
        confirm_password = forms.CharField()