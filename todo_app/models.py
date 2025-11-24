from django.db import models


class Priority(models.Model):
    PRIORITY_LEVEL = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low')
    ]
    name = models.CharField(max_length=200, choices=PRIORITY_LEVEL)     # High, Medium, Low
    level = models.IntegerField()       # 1=high, 2=medium, 3=low
    
    def __str__(self):
        return f"{self.name} {self.level}"


class Task(models.Model):
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    is_completed = models.BooleanField(default=False)
    # Link with Priority
    priority = models.ForeignKey(
        Priority,
        on_delete=models.SET_NULL,  # If priority deleted -> Task stays, priority becomes NULL
        null=True, blank=True, related_name='tasks'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.id}. {self.title}|{self.description}|{self.is_completed}|{self.created_at.strftime('%d-%m-%y %I:%M %p')}|{self.updated_at.strftime('%d-%m-%y %I:%M %p')}"
   

class Reminders(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="reminders")
    remind_at = models.DateTimeField()
    message = models.CharField(max_length=200, blank=True)
    
    def __str__(self) -> str:
        return f"Reminder for {self.task.title} at {self.remind_at}"
    