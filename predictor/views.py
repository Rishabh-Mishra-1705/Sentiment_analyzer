from django.shortcuts import render

# Create your views here.
import logging

from django.shortcuts import render
from django.views.decorators.http import require_http_methods

from .forms import SentimentForm
from .utils import predict_sentiment

logger = logging.getLogger(__name__)


def home(request):
    form = SentimentForm()
    return render(request, 'home.html', {'form': form})


@require_http_methods(["GET", "POST"])
def predict_view(request):
    result = None
    form = SentimentForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        text = form.cleaned_data['text']
        try:
            result = predict_sentiment(text)
        except ValueError as e:
            form.add_error('text', str(e))
        except FileNotFoundError:
            logger.error("Model files missing.")
            form.add_error(None, "Prediction service is temporarily unavailable.")
        except Exception:
            logger.exception("Unexpected error during prediction.")
            form.add_error(None, "Something went wrong while analyzing the text.")

    return render(request, 'home.html', {'form': form, 'result': result})