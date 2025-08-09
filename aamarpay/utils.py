from rest_framework.response import Response


# Function for the custom api resopnse
def api_response(success: bool, message: str, result=None, status=None):

    if status is None:
        raise ValueError("HTTP status code (status) is required for api_response")

    return Response({
        "success": success,
        "message": message,
        "result": result if result is not None else {}
    }, status=status)
