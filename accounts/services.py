from .models import CustomUser

class AccountService:
    @staticmethod
    def get_staff_by_role(role):
        return CustomUser.objects.filter(role=role)

    @staticmethod
    def change_user_role(user_id, new_role):
        user = CustomUser.objects.get(pk=user_id)
        user.role = new_role
        user.save()
        return user
