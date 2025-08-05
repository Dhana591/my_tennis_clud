
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from itsdangerous import URLSafeTimedSerializer

from django.conf import settings

def generate_token(member):
    serializer = URLSafeTimedSerializer(settings.SECRET_KEY)
    token = serializer.dumps(member.id, salt='email-verify')
    uid = urlsafe_base64_encode(force_bytes(member.id))
    return f"{uid}/{token}"

def verify_token(uidb64, token, max_age=3600):  # 1 hour validity
    serializer = URLSafeTimedSerializer(settings.SECRET_KEY)
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        member_id = serializer.loads(token, salt='email-verify', max_age=max_age)
        if str(member_id) == uid:
            return int(uid)
    except Exception:
        return None
