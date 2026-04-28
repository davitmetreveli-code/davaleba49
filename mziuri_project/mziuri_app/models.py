from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    university = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)


class Professor(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    department = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)


class Skill(models.Model):
    name = models.CharField(max_length=100)


class RecommendationRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='requests')
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE, related_name='requests')
    message = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)


class RecommendationLetter(models.Model):
    request = models.OneToOneField(RecommendationRequest, on_delete=models.CASCADE, related_name='letter')
    content = models.TextField()
    skills = models.ManyToManyField(Skill, related_name='letters')
    created_at = models.DateTimeField(auto_now_add=True)