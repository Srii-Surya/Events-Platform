from rest_framework_simplejwt.views import TokenViewBase
from .jwt_serializer import EmailTokenSerializer


class EmailTokenView(TokenViewBase):

    serializer_class = EmailTokenSerializer