from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from wordpredictor.src import RegexWordPredictor, FuzzyWordPredictor

# Create your views here.
regex_predictor = RegexWordPredictor()
fuzzy_predictor = FuzzyWordPredictor()


@swagger_auto_schema(
    method='get',
    manual_parameters=[
        openapi.Parameter(
            'query',
            openapi.IN_QUERY,
            description="Enter the starting letters of the word",
            type=openapi.TYPE_STRING,
            required=True
        ),
    ],
    responses={200: openapi.Response("Success")}
)
@api_view(['GET'])
def predict_word(request):
    """API endpoint to predict words based on the input string."""
    input_str = request.query_params.get('query', '')
    max_results = int(request.query_params.get('max_results', 10))

    if not input_str:
        return Response(
            {"error": "No input string provided."},
            status=status.HTTP_400_BAD_REQUEST
        )

    regex_predictions = regex_predictor.find_matches(
        input_str, max_results=max_results
    )
    fuzzy_predictions = fuzzy_predictor.find_matches(
        input_str, max_results=max_results
    )

    combined_predictions = {
        "predictions": regex_predictions + fuzzy_predictions
    }

    return Response(combined_predictions, status=status.HTTP_200_OK)
