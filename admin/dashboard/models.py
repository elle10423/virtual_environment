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

    # 📋 REPORT TYPE CHOICES
    REPORT_TYPE_CHOICES = [
        ('complaint', 'Complaint'),
        ('accident', 'Accident Report'),
    ]

    # 🗂️ COMPLAINT CATEGORY CHOICES
    CATEGORY_CHOICES = [
        ('noise', 'Noise Complaint'),
        ('dispute', 'Neighbor Dispute'),
        ('violation', 'Ordinance Violation'),
        ('vandalism', 'Vandalism'),
        ('other', 'Other'),
    ]

    # 🚗 ACCIDENT INCIDENT TYPE CHOICES
    INCIDENT_TYPE_CHOICES = [
        ('road', 'Road Accident'),
        ('fire', 'Fire Incident'),
        ('medical', 'Medical Emergency'),
        ('flood', 'Flood / Calamity'),
        ('other', 'Other'),
    ]

    # 📝 CORE DETAILS
    title = models.CharField(max_length=100)
    content = models.TextField()

    # 📋 REPORT TYPE (complaint or accident)
    report_type = models.CharField(
    max_length=20,
    choices=[('complaint', 'Complaint'), ('accident', 'Accident')],
    default='complaint'
)

    # 🗂️ COMPLAINT CATEGORY (used when report_type = complaint)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        null=True,
        blank=True
    )

    # 🚗 ACCIDENT INCIDENT TYPE (used when report_type = accident)
    incident_type = models.CharField(
        max_length=20,
        choices=INCIDENT_TYPE_CHOICES,
        null=True,
        blank=True
    )

    # 📍 LOCATION (used when report_type = accident)
    location = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )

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
    meeting_date = models.DateField(null=True, blank=True)
    meeting_time = models.TimeField(null=True, blank=True)

    # 🕒 CREATED DATE
    created_at = models.DateTimeField(auto_now_add=True)

    # 📷 IMAGE EVIDENCE
    image = models.ImageField(
        upload_to='evidence/',
        null=True,
        blank=True
    )

    # 🧠 STRING REPRESENTATION
    def __str__(self):
        return f"[{self.get_report_type_display()}] {self.title} ({self.priority})"

    # ⚙️ DEFAULT ORDERING
    class Meta:
        ordering = ['-created_at']