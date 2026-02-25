"""
Gestion centralisée des erreurs API (réponses JSON cohérentes).
"""
from rest_framework.views import exception_handler
from rest_framework.response import Response


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        custom = {
            "success": False,
            "error": True,
            "message": "Une erreur s'est produite.",
            "details": response.data,
            "status_code": response.status_code,
        }
        return Response(custom, status=response.status_code)
    return response
