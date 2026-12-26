from slowapi import Limiter
from slowapi.util import get_remote_address


def get_user_key(request):
    user_id = getattr(request.state, "user_id", None)

    if user_id:
        return f"user:{user_id}"

    return f"ip:{get_remote_address(request)}"


limiter = Limiter(key_func=get_user_key)