from django import forms
from .models import CustomUser

class SignUpForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={"class" : "auth-card"}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={"class" : "auth-card"}))

    class Meta:
        model = CustomUser
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
        ]

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password')
        p2 = cleaned_data.get('confirm_password')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords do not match")
        
        return cleaned_data
    
    def save(self, commit = True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user
        

class LoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={'class':"auth-card"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class':"auth-card"}))