from django.views.generic import DetailView
from ..models import Shipment

class DispatchView(DetailView):
    model = Shipment
    template_name = "dispatch.html"
    context_object_name = "data"

    def get_object(self, queryset = None):
        return Shipment.objects.get(dispatcher=self.request.user)