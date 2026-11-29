from odoo import fields, models

CHECK_OVERDUE_INVOICES_PARAM = (
    "partner_member_certificate_report_check_for_overdue_invoices."
    "check_overdue_invoices"
)


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    member_certificate_check_overdue_invoices = fields.Boolean(
        string="Member Certificate: Check for Overdue Invoices",
        config_parameter=CHECK_OVERDUE_INVOICES_PARAM,
        help="Contacts with overdue subscription invoices cannot print their "
        "membership certificate from the portal",
    )
