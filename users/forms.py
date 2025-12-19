from django import forms 
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User 
from django.core.exceptions import ValidationError

class CustomRegistrationFrom(UserCreationForm):
    username = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'mainPageRegistration-content__fieldInput',
            'placeholder': 'Имя пользователя',
            'type': 'username',
        })
    )

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'mainPageRegistration-content__fieldInput',
            'placeholder': 'Электронная почта',
            'type': 'email',
        })
    )

    password1 = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'class': 'mainPageRegistration-content__fieldInput',
            'placeholder': 'Пароль',
            'type': 'password',
        })
    )

    
    def __init__(self, *args, **kwargs):
        super(UserCreationForm, self).__init__(*args, **kwargs)
        del self.fields['password2']
    

    class Meta:
        model = User 
        fields = ('username', 'email', 'password1')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("Пользователь с таким email уже существует.")
        return email
    

class CustomAuthForm(AuthenticationForm):
    username = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'mainPageRegistration-content__fieldInput',
            'placeholder': 'Имя пользователя',
            'type': 'username',
        })
    )

    password1 = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'class': 'mainPageRegistration-content__fieldInput',
            'placeholder': 'Пароль',
            'type': 'password',
        })
    )
    
    class Meta:
        model = User
        fields = ('username', 'password1')

    