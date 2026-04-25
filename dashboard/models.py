from django.db import models

class Dashboard(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Widget(models.Model):
    dashboard = models.ForeignKey(Dashboard, related_name='widgets', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    data = models.JSONField()

    def __str__(self):
        return self.name