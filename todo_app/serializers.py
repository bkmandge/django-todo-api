from rest_framework import serializers
from .models import Task, Priority, Reminders


class RemindersSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reminders
        fields = '__all__'


class TaskSerializer(serializers.ModelSerializer):
    reminders = RemindersSerializer(many=True, read_only=True)
    
    class Meta:
        model = Task
        fields = '__all__'


class PrioritySerializer(serializers.ModelSerializer):
    # tasks is the related_name from model
    tasks = TaskSerializer(many=True, read_only=True)
    
    class Meta:
        model = Priority
        fields = ['id', 'name', 'level', 'tasks']




