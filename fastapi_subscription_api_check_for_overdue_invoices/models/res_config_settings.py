from odoo import fields, models

CHECK_OVERDUE_INVOICES_PARAM = (
    "fastapi_subscription_api_check_for_overdue_invoices.check_overdue_invoices"
)


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    subscription_api_check_overdue_invoices = fields.Boolean(
        string="Subscription API: Check for Overdue Invoices",
        config_parameter=CHECK_OVERDUE_INVOICES_PARAM,
        help="Contacts with overdue subscription invoices are reported as "
        "non-members by the subscription status API",
    )
