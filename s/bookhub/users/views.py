from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from django.shortcuts import render, redirect
from django.contrib import messages
from django import forms

def register(request):
    class RegisterForm(forms.Form):
        username = forms.CharField(label='Логин', max_length=150)
        password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput)
        password2 = forms.CharField(label='Повторите пароль', widget=forms.PasswordInput)
        
        def clean_username(self):
            username = self.cleaned_data["username"]
            if User.objects.filter(username=username).exists():
                raise forms.ValidationError("Пользователь с таким именем уже существует.")
            return username
        
        def clean(self):
            cleaned = super().clean()
            if cleaned.get('password1') != cleaned.get('password2'):
                raise forms.ValidationError('Пароли не совпадают!')
            return cleaned

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password1"]
            )
            user.save()
            login(request, user)
            messages.success(request, 'Добро пожаловать на BookHub!')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, "users/register.html", {"form": form})


