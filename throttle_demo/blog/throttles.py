from rest_framework.throttling import UserRateThrottle

class CustomPostThrottle(UserRateThrottle):
    scope = 'custom_post'  # matches the rate in settings.py