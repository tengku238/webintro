from django import forms
from django.contrib.auth.models import User
from .models import Post

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Address'}),
        }
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['text_content', 'image']
        widgets = {
            'text_content': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Apa yang sedang kamu pikirkan?'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }