from django.db import models
from django.contrib.auth.models import User

class Project(models.Model):
    title = models.CharField(max_length=128, verbose_name='Название проекта')
    decription = models.TextField(verbose_name='Описание проекта')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    statusChoices = [('active', 'Активный'), ('completed', 'Завершенный'), ('on_hold', 'На паузе')]

    status = models.CharField(
        max_length=20,
        choices=statusChoices,
        default='active',
        verbose_name='Статус проекта'
    )
 
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects', verbose_name='Владелец')

    class Meta:
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Task(models.Model):
    title = models.CharField(max_length=128, verbose_name='Название задания')
    decription = models.TextField(blank=True, verbose_name='Описание задания') # вопрос blank

    statusChoices = [('todo', 'К выполнению'), ('in_progress', 'В процессе'), ('review', 'На проверке'), ('done', 'Выполнено')]

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks', verbose_name='Проект')

    status = models.CharField(
        max_length=20,
        choices=statusChoices,
        default='active',
        verbose_name='Статус задания'
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    due_date = models.DateField(null=True, blank=True, verbose_name='Срок выполнения')

    assigned_to = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_tasks',
        verbose_name='Исполнитель'
    )

    class Meta:
        verbose_name = 'Задание'
        verbose_name_plural = 'Задания'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"