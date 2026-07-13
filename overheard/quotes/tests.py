from django.test import TestCase
from django.urls import reverse

from .models import Quote


class QuoteTests(TestCase):
    def test_str_representation(self):
        q = Quote.objects.create(text="Hello world", location="Lab 3")
        self.assertIn("Lab 3", str(q))

    def test_upvote_increments(self):
        q = Quote.objects.create(text="Nice", location="Canteen")
        self.client.post(reverse("quotes:upvote", args=[q.pk]))
        q.refresh_from_db()
        self.assertEqual(q.upvotes, 1)

    def test_create_via_form(self):
        response = self.client.post(
            reverse("quotes:create"),
            {"text": "Overheard this", "location": "Elevator", "submitted_by": ""},
        )
        self.assertEqual(response.status_code, 302)  # redirect after save
        self.assertEqual(Quote.objects.count(), 1)
