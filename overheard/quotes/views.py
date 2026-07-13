import json

from django.db.models import F
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt

from .forms import QuoteForm
from .models import Quote


def quote_list(request):
    active_location = request.GET.get("location", "").strip()

    quotes = Quote.objects.all()
    if active_location:
        quotes = quotes.filter(location__icontains=active_location)

    locations = (
        Quote.objects.exclude(location="")
        .values_list("location", flat=True)
        .distinct()
        .order_by("location")
    )

    return render(
        request,
        "quotes/quote_list.html",
        {
            "quotes": quotes,
            "locations": locations,
            "active_location": active_location,
        },
    )


def quote_create(request):
    if request.method == "POST":
        form = QuoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("quotes:list")
    else:
        form = QuoteForm()
    return render(request, "quotes/quote_form.html", {"form": form})


def quote_upvote(request, pk):
    if request.method == "POST":
        Quote.objects.filter(pk=pk).update(upvotes=F("upvotes") + 1)
    return redirect("quotes:list")


def _as_dict(quote):
    return {
        "id": quote.id,
        "text": quote.text,
        "location": quote.location,
        "submitted_by": quote.submitted_by,
        "upvotes": quote.upvotes,
        "created_at": quote.created_at.isoformat(),
    }


@csrf_exempt
def api_quotes(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body or b"{}")
        except json.JSONDecodeError:
            return JsonResponse({"error": "invalid JSON"}, status=400)
        if not data.get("text") or not data.get("location"):
            return JsonResponse(
                {"error": "text and location are required"}, status=400
            )
        quote = Quote.objects.create(
            text=data["text"],
            location=data["location"],
            submitted_by=data.get("submitted_by") or "Anonymous",
        )
        return JsonResponse(_as_dict(quote), status=201)

    quotes = [_as_dict(q) for q in Quote.objects.all()]
    return JsonResponse({"count": len(quotes), "quotes": quotes})
