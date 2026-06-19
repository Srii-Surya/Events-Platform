from rest_framework.permissions import BasePermission
class IsSeeker(BasePermission):

    def has_permission(
        self,
        request,
        view
    ):
        return (
            request.user.userprofile.role
            == "SEEKER"
        )
class IsFacilitator(BasePermission):

    def has_permission(
        self,
        request,
        view
    ):
        return (
            request.user.userprofile.role
            == "FACILITATOR"
        )