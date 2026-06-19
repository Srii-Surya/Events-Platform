from rest_framework.permissions import BasePermission


class IsFacilitator(BasePermission):

    def has_permission(
        self,
        request,
        view
    ):

        if request.method in [
            'POST',
            'PUT',
            'PATCH',
            'DELETE'
        ]:

            return (
                request.user.userprofile.role
                == 'FACILITATOR'
            )

        return True