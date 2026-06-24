from rest_framework import viewsets,status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import WikiPage,WikiRevision
from .serializers import WikiPageSerializer
from .permissions import IsPageOwner

class WikiPageViewSet(viewsets.ModelViewSet):
    queryset=WikiPage.objects.all()
    serializer_class=WikiPageSerializer

    def get_permissions(self):
        perms=super().get_permissions()
        if self.action in ["update","partial_update","destroy"]:
            perms.append(IsPageOwner())
        return perms

    def perform_create(self,serializer):
        page=serializer.save(created_by=self.request.user)
        WikiRevision.objects.create(page=page,content=page.content,owner=self.request.user)

    def perform_update(self,serializer):
        page=serializer.save()
        WikiRevision.objects.create(page=page,content=page.content,owner=self.request.user)

    @action(detail=True,methods=["post"],url_path="restore-revision")
    def restore_revision(self,request,pk=None):
        page=self.get_object()
        rid=request.data.get("revision_id")
        try:
            rev=WikiRevision.objects.get(id=rid,page=page)
        except WikiRevision.DoesNotExist:
            return Response({"detail":"Revision not found"},status=404)
        if rev.owner!=request.user:
            return Response({"detail":"You do not own this revision"},status=403)
        page.content=rev.content
        page.save()
        WikiRevision.objects.create(page=page,content=rev.content,owner=request.user)
        return Response(WikiPageSerializer(page).data,status=200)
