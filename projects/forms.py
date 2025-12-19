from django import forms 
from .models import Task, Project
from django.utils import timezone
from django.contrib.auth.models import User

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'decription', 'status']

        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'введите название проекта', 'class': 'form-control'}),
            'decription': forms.Textarea(attrs={'placeholder': 'введите описание проекта', 'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'})
        }

        labels = {
            'title': 'Название проекта',
            'decription': 'Описание проекта',
            'status': 'Статус проекта',
        }


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'decription', 'status', 'due_date', 'assigned_to']

        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'введите название задания', 'class': 'form-control'}),
            'decription': forms.Textarea(attrs={'placeholder': 'введите описание задания', 'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'due_date': forms.DateInput(attrs={'type': 'date', 'min': timezone.now().date().isoformat(), 'class': 'form-control'}),
            'assigned_to': forms.Select(attrs={'class': 'form-control'})
        }

        labels = {
            'title': 'Название задания',
            'decription': 'Описание',
            'status': 'Статус',
            'due_date': 'Срок выполнения',
            'assigned_to': 'Исполнитель',
        }

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['assigned_to'].queryset = User.objects.filter(is_active=True)
            self.fields['assigned_to'].required = False