from django.db import models
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk}, category: {self.name}"


class New(models.Model):
    turi = models.ForeignKey(Category, on_delete=models.CASCADE)
    type = models.CharField(max_length=150)
    name = models.CharField(max_length=150)
    text = models.CharField(max_length=150)
    video = models.FileField(upload_to='videos/', null=True, blank=True,
                             validators=[FileExtensionValidator(['mp4','avi'], 'faqat mp4 va avi turdagi formatlarga ruxsat berilagan')])
    image = models.ImageField(upload_to='images/', blank=True, null=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk}, new: {self.name}"

    def clean(self):
        errors = []

        if len(self.name) < 3:
            errors.append("Ism kamida 3 ta belgidan iborat bo'lishi kerak!")

        if errors:
            raise ValidationError(errors)


class Comment(models.Model):
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    book = models.ForeignKey(New, on_delete=models.PROTECT, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.PROTECT)


    def __str__(self):
        return self.text
    
    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.text}"
