from odoo import models

from .res_config_settings import CHECK_OVERDUE_INVOICES_PARAM


class ResPartner(models.Model):
    _inherit = "res.partner"

    def _subscription_api_is_member(self):
        """Override the default check to check also overdue invoices"""

        # If not even a member, no need to check invoices
        is_member = super()._subscription_api_is_member()
        if not is_member:
            return is_member

        # sudo: system parameters are admin-only; keeps working even if the
        # caller does not pass a sudo'd partner.
        check_overdue_invoices = (
            self.env["ir.config_parameter"]
            .sudo()
            .get_param(CHECK_OVERDUE_INVOICES_PARAM)
        )

        # Return just the default check if setting is not turned on
        if not check_overdue_invoices:
            return is_member

        return not self.has_overdue_subscription_invoices
