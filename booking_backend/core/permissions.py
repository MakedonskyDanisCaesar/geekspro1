from rest_framework import permissions

class IsServiceOwnerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # obj is Service
        user = request.user
        if request.method in permissions.SAFE_METHODS:
            return True
        return user.is_authenticated and (obj.owner == user or user.role == 'admin')

class IsSlotOwnerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # obj is TimeSlot
        user = request.user
        if request.method in permissions.SAFE_METHODS:
            return True
        return user.is_authenticated and (obj.service.owner == user or user.role == 'admin')

class IsBookingOwnerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # obj is Booking
        user = request.user
        if request.method in permissions.SAFE_METHODS:
            return True
        return user.is_authenticated and (obj.user == user or obj.slot.service.owner == user or user.role == 'admin')
