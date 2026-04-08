from django.db import models


class Post(models.Model):

    # 📊 STATUS CHOICES
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Ongoing', 'Ongoing'),
        ('Resolved', 'Resolved'),
    ]

    # 🚨 PRIORITY CHOICES
    PRIORITY_CHOICES = [
        ('Urgent', 'Urgent'),
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]

    # 📝 COMPLAINT DETAILS
    title = models.CharField(max_length=100)
    content = models.TextField()

    # 📊 STATUS FIELD
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    # 🚨 PRIORITY FIELD
    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='Medium'
    )

    # 📅 MEETING SCHEDULING
    meeting_date = models.DateField(
        null=True,
        blank=True
    )

    meeting_time = models.TimeField(
        null=True,
        blank=True
    )

    # 🕒 CREATED DATE
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    # 📷 IMAGE EVIDENCE
    image = models.ImageField(
        upload_to='evidence/',
        null=True,
        blank=True
    )

    # 🧠 STRING REPRESENTATION
    def __str__(self):
        return f"{self.title} ({self.priority})"

    # ⚙️ OPTIONAL: DEFAULT ORDERING
    class Meta:
        ordering = ['-created_at']