from django.db import models


class Report(models.Model):

    TOPIC_CHOICES = [
        ("healthcare", "Healthcare"),
        ("manufacturing", "Manufacturing & Industry 4.0"),
        ("vehicles", "Autonomous Vehicles & Drones"),
        ("service", "Service Robots"),
    ]

    student_name = models.CharField(max_length=100)

    roll_number = models.CharField(max_length=50)

    title = models.CharField(max_length=200)

    topic = models.CharField(
        max_length=50,
        choices=TOPIC_CHOICES
    )

    content = models.TextField()

    references = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def word_count(self):
        return len(self.content.split())

    def __str__(self):
        return self.title