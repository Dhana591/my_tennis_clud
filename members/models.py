
from django.db import models
from django.utils.timezone import now
import uuid

class Member(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(null=True, blank=True)
    is_verified = models.BooleanField(default=False)  # To track verification
    joined_date = models.DateField(default=now)
    updated_at = models.DateTimeField(auto_now=True)
    details = models.TextField(blank=True)
    token = models.CharField(max_length=100, blank=True, null=True)  # 🔐 Verification token

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def generate_token(self):
        """Generates and saves a new unique token."""
        self.token = uuid.uuid4().hex
        self.save()
