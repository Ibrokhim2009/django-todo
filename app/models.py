from django.db import models

# Create your models here.


class Todo(models.Model):
    
    text = models.TextField('todo yozing')
    date = models.DateTimeField(blank=True,null=True)
    
    
    def __str__(self):
        return f'{self.text}'