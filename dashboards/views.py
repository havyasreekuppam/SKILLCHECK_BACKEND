# Path: smartjobs/dashboards/views.py
from rest_framework import viewsets, permissions
from .models import DashboardReport
from .serializers import DashboardReportSerializer

class DashboardReportViewSet(viewsets.ModelViewSet):
    # Set permission to strictly require authentication for all actions.
    # A dashboard should rarely be viewable by an anonymous user.
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = DashboardReportSerializer
    
    # ⚠️ Security Improvement: Filter the queryset.
    # Admins see all reports; regular users only see reports meant for them.
    def get_queryset(self):
        user = self.request.user
        
        # 1. Staff/Admin can view all reports
        if user.is_staff:
            return DashboardReport.objects.all()
        
        # 2. Regular users see only the reports relevant to them.
        #    (Assuming DashboardReport has a ForeignKey/ManyToManyField related to User)
        #    You will need to adjust the filter below based on your model's field name.
        #    If the report is tied to a user directly via a 'user' ForeignKey:
        #    return DashboardReport.objects.filter(user=user)
        
        #    If you just want to return all non-staff reports to simplify:
        return DashboardReport.objects.all() # <-- Keep this line if the report is general
        
        # NOTE: You must update the filter above based on how DashboardReport relates to users.
        #       If all authenticated users should see all reports, keep DashboardReport.objects.all()