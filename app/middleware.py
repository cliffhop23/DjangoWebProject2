from django.contrib import auth

class SessionProtectionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            session_ip = request.session.get('user_ip')
            session_user_agent = request.session.get('user_agent')

            request_ip = request.META.get('REMOTE_ADDR')
            request_user_agent = request.META.get('HTTP_USER_AGENT')

            if session_ip and session_user_agent:
                if session_ip != request_ip or session_user_agent != request_user_agent:
                    auth.logout(request)

        response = self.get_response(request)
        return response