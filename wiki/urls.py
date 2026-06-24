from rest_framework.routers import DefaultRouter
from .views import WikiPageViewSet
router=DefaultRouter()
router.register("wiki-pages",WikiPageViewSet,basename="wiki-page")
urlpatterns=router.urls
