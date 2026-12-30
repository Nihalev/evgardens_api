from rest_framework.throttling import SimpleRateThrottle


class IpRateThrottle(SimpleRateThrottle):
    scope = 'api'

    def get_cache_key(self, request, view):
        forwarded = request.META.get('HTTP_X_FORWARDED_FOR', '')
        address = forwarded.split(',')[0].strip() or request.META.get('REMOTE_ADDR', 'unknown')
        return self.cache_format % {'scope': self.scope, 'ident': address}
