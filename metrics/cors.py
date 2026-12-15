from django.conf import settings
from django.http import HttpResponse
from django.utils.cache import patch_vary_headers


class ReadOnlyApiCorsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        origin = request.headers.get('Origin', '')
        allowed = origin in settings.CORS_ALLOWED_ORIGINS
        if request.method == 'OPTIONS' and request.path.startswith('/api/'):
            response = HttpResponse(status=204)
            if allowed:
                response['Access-Control-Allow-Methods'] = 'GET, OPTIONS'
                response['Access-Control-Allow-Headers'] = 'Accept, Content-Type'
                response['Access-Control-Max-Age'] = '600'
        else:
            response = self.get_response(request)

        if allowed and request.path.startswith('/api/'):
            response['Access-Control-Allow-Origin'] = origin
            patch_vary_headers(response, ('Origin',))
        return response
