from odoo import models


class ResPartner(models.Model):
    _inherit = "res.partner"

    def _subscription_api_is_member(self):
        """Return whether the partner counts as a member for the subscription API.

        Extension point for modules that add further membership conditions.
        The subscription API calls this on a sudo'd partner, because the API
        user has no access rights; overrides must not write or expose data.
        """
        self.ensure_one()
        active_subscription = self.env["sale.subscription"].search(
            [
                ("partner_id", "=", self.id),
                ("stage_id.type", "=", "in_progress"),
                (
                    "sale_subscription_line_ids.product_id."
                    "subscription_api_check_count_as_active",
                    "=",
                    True,
                ),
            ],
            limit=1,
        )
        return bool(active_subscription)
