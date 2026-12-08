import logging
from django.dispatch import receiver
from django.utils.translation import gettext_lazy as _

from pretix.base.logentrytype_registry import log_entry_types
from pretix.base.logentrytypes import OrderLogEntryType
from pretix.base.settings import settings_hierarkey
from pretix.base.signals import register_payment_providers

logger = logging.getLogger(__name__)


@receiver(register_payment_providers, dispatch_uid="payment_saferpay")
def register_payment_provider(sender, **kwargs):
    from .payment import (
        SaferpayBancontact, SaferpayCC, SaferpayEPrzelewy, SaferpayEPS,
        SaferpayGiropay, SaferpayIdeal, SaferpayPaydirekt, SaferpayPayPal,
        SaferpayPostfinanceCard, SaferpayPostfinancePay, SaferpayPostfinanceEfinance,
        SaferpaySepadebit, SaferpaySettingsHolder, SaferpaySofort,
        SaferpayTwint, SaferpayWero,
    )

    return [
        SaferpayBancontact,
        SaferpayEPrzelewy,
        SaferpayCC,
        SaferpayEPS,
        SaferpayGiropay,
        SaferpayIdeal,
        SaferpayPaydirekt,
        SaferpayPayPal,
        SaferpayPostfinanceCard,
        SaferpayPostfinanceEfinance,
        SaferpayPostfinancePay,
        SaferpaySepadebit,
        SaferpaySettingsHolder,
        SaferpaySofort,
        SaferpayTwint,
        SaferpayWero,
    ]


@log_entry_types.new_from_dict({
    "pretix_saferpay.event.paid": _("Payment captured."),
    "pretix_saferpay.event.captured": _("Payment captured."),
    "pretix_saferpay.event.authorized": _("Payment authorized."),
})
class SaferpayEventLogEntryType(OrderLogEntryType):
    def display(self, logentry, data):
        return _("Saferpay reported an event: {}").format(self.plain)


settings_hierarkey.add_default("payment_saferpay_method_cc", True, bool)
