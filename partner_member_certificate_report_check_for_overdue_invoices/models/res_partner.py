from odoo import models

from .res_config_settings import CHECK_OVERDUE_INVOICES_PARAM


class ResPartner(models.Model):
    _inherit = "res.partner"

    def _can_print_member_certificate(self):
        """Override the default check to check also overdue invoices"""

        # If printing is not allowed anyway, no need to check invoices
        can_print = super()._can_print_member_certificate()
        if not can_print:
            return can_print

        # sudo: system parameters are admin-only and the caller is a portal user.
        check_overdue_invoices = (
            self.env["ir.config_parameter"]
            .sudo()
            .get_param(CHECK_OVERDUE_INVOICES_PARAM)
        )

        # Return just the default check if setting is not turned on
        if not check_overdue_invoices:
            return can_print

        return not self.has_overdue_subscription_invoices
