from odoo import _, api, models
from odoo.exceptions import AccessError


class ReportMemberCertificate(models.AbstractModel):
    _name = "report.partner_member_certificate_report.member_certificate"
    _description = "Membership Certificate Report"

    @api.model
    def _get_report_values(self, docids, data=None):
        partners = self.env["res.partner"].browse(docids)
        # The generic /report route is open to portal users too, so the portal
        # printing rules are enforced here and not only in the portal route.
        if not self.env.user._is_internal():
            self._check_portal_print_access(partners)
        return {
            "doc_ids": docids,
            "doc_model": "res.partner",
            "docs": partners,
        }

    @api.model
    def _check_portal_print_access(self, partners):
        own_partner = self.env.user.partner_id
        if partners != own_partner:
            raise AccessError(_("You can only print your own membership certificate."))
        if not own_partner._can_print_member_certificate():
            raise AccessError(
                _("Membership certificate printing is not possible for your account.")
            )
