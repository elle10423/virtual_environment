from django.db import models


class Post(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Ongoing', 'Ongoing'),
        ('Resolved', 'Resolved'),
    ]

    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Urgent', 'Urgent'),
    ]

    title = models.CharField(max_length=100)
    content = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    # 🚨 PRIORITY FIELD (FIXED FOR EXISTING DATA)
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='Low',   # ✅ prevents IntegrityError
        null=True,
        blank=True
    )

    # 📅 MEETING SCHEDULING
    meeting_date = models.DateField(null=True, blank=True)
    meeting_time = models.TimeField(null=True, blank=True)

    # 🕒 AUTO TIMESTAMP
    created_at = models.DateTimeField(auto_now_add=True)

    # 📷 IMAGE EVIDENCE
    image = models.ImageField(
        upload_to='evidence/',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.title