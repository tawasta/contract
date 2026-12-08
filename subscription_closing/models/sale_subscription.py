from odoo import _, fields, models


class SaleSubscription(models.Model):
    _inherit = "sale.subscription"

    def write(self, vals):
        # subscription_oca clears close_reason_id whenever the stage becomes
        # closed, which would drop the reason chosen in the close wizard

        # If stage isn't changing, no need to do anything
        if "stage_id" not in vals:
            return super().write(vals)

        # Get the reasons before the clearing write()
        subscriptions_by_reason = self._get_subscriptions_by_close_reason(vals)
        res = super().write(vals)

        # ...and put them back after.
        self._restore_close_reason(subscriptions_by_reason)
        return res

    def _get_subscriptions_by_close_reason(self, vals):
        # If a closing reason was given in the same write, it wins over a stored one
        # the subscription may have had from before (if it got closed and re-opened).
        if "close_reason_id" in vals:
            close_reason = self.env["sale.subscription.close.reason"].browse(
                vals["close_reason_id"]
            )
            return {close_reason: self}
        return self.grouped("close_reason_id")

    def _restore_close_reason(self, subscriptions_by_reason):
        # Only closed subscriptions lose their reason, no need to handle others.
        for close_reason, subscriptions in subscriptions_by_reason.items():
            if not close_reason:
                continue
            closed_subscriptions = subscriptions.filtered(
                lambda s: s.stage_id.type == "post"
            )
            if closed_subscriptions:
                closed_subscriptions.write({"close_reason_id": close_reason.id})

    def _action_close_subscription(self):
        for record in self:
            if record.in_progress:
                stage = record.stage_id
                closed_stage = self.env["sale.subscription.stage"].search(
                    [("type", "=", "post")], limit=1
                )
                if stage != closed_stage:
                    values = {
                        "stage_id": closed_stage.id,
                        "date": fields.Date.today().isoformat(),
                        # Auto-archive
                        # "active": False
                    }
                    record.write(values)

                msg = _("Stopped subscription '%s'", record.name)
                record.modification_add(msg)

    def cron_subscription_management(self):
        res = super().cron_subscription_management()

        closed_stage = self.env["sale.subscription.stage"].search(
            [("type", "=", "post")], limit=1
        )

        subscriptions = self.search(
            [
                ("stage_id", "!=", closed_stage.id),
            ]
        )

        for subscription in subscriptions:
            subscription_ended = (
                subscription.date and subscription.date <= fields.Date.today()
            )
            if subscription_ended or not subscription.sale_subscription_line_ids:
                # Close ended subscriptions and subscriptions without active lines
                subscription._action_close_subscription()

        return res
