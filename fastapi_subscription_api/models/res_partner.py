from odoo import models


class ResPartner(models.Model):
    _inherit = "res.partner"

    def _subscription_api_is_member(self):
        """Return whether the partner counts as a member for the subscription API.

        The member is the partner of the subscription line, not of the
        subscription, so that a subscription paid by someone else still makes
        the person on the line a member.

        Extension point for modules that add further membership conditions.
        """
        self.ensure_one()
        active_line = self.env["sale.subscription.line"].search(
            [
                ("partner_id", "=", self.id),
                ("sale_subscription_id.active", "=", True),
                ("sale_subscription_id.stage_id.type", "=", "in_progress"),
                ("product_id.subscription_api_check_count_as_active", "=", True),
            ],
            limit=1,
        )
        return bool(active_line)
