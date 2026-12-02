from django.urls import include, path
from pretix.multidomain import event_url

from .views import ReturnView, LegacyWebhookView, WebhookView, redirect_view

event_patterns = [
    path(
        "saferpay/",
        include(
            [
                event_url(  # TODO: remove after pretix 2027.06
                    r"^webhook/(?P<payment>[0-9]+)/(?P<action>[^/]+)/$",
                    LegacyWebhookView.as_view(),
                    name="legacywebhook",
                    require_live=False,
                ),
                event_url(
                    r"^webhook/(?P<order>[^/]+)/(?P<payment>[0-9]+)/(?P<action>[^/]+)/(?P<hash>[^/]+)/$",
                    WebhookView.as_view(),
                    name="webhook",
                    require_live=False,
                ),
                path("redirect/", redirect_view, name="redirect"),
                path(
                    "return/<str:order>/<str:hash>/<int:payment>",
                    ReturnView.as_view(),
                    name="return",
                ),
            ]
        ),
    ),
]
