from rest_framework import generics
from .models import Branch, Process, Deal
from .serializers import BranchSerializer, ProcessSerializer, DealSerializer


class BranchListAPIView(generics.ListAPIView):
	queryset = Branch.objects.all()
	serializer_class = BranchSerializer


class BranchRetrieveAPIView(generics.RetrieveAPIView):
	queryset = Branch.objects.all()
	serializer_class = BranchSerializer


class ProcessListAPIView(generics.ListAPIView):
	serializer_class = ProcessSerializer

	def get_queryset(self):
		qs = Process.objects.select_related('branch').all()
		branch_id = self.request.query_params.get('branch_id')
		if branch_id:
			qs = qs.filter(branch_id=branch_id)
		return qs


class ProcessRetrieveAPIView(generics.RetrieveAPIView):
	queryset = Process.objects.select_related('branch').all()
	serializer_class = ProcessSerializer


class DealListAPIView(generics.ListAPIView):
	serializer_class = DealSerializer

	def get_queryset(self):
		qs = Deal.objects.select_related('process', 'client', 'process__branch').all()
		process_id = self.request.query_params.get('process_id')
		if process_id:
			qs = qs.filter(process_id=process_id)
		return qs


class DealRetrieveAPIView(generics.RetrieveAPIView):
	queryset = Deal.objects.select_related('process', 'client').all()
	serializer_class = DealSerializer
