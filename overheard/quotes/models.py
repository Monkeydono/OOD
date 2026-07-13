from django.db import models


class Quote(models.Model):
    text = models.TextField("Overheard line")
    location = models.CharField("Heard where", max_length=100)
    submitted_by = models.CharField(
        "Posted by", max_length=50, default="Anonymous", blank=True
    )
    upvotes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        preview = self.text if len(self.text) <= 40 else self.text[:40] + "..."
        return f'"{preview}" @ {self.location}'
