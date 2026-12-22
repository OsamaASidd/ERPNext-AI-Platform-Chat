import re

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import get_url

from ai_platform_chat import passes

ADDRESS = re.compile(r"^(https://[a-z0-9.-]+(:\d{1,5})?|http://(localhost|127\.0\.0\.1)(:\d{1,5})?)$")


class AIPlatformChatSettings(Document):
    def validate(self):
        self.platform_url = self._address(self.platform_url, _("Platform address"))
        self.issuer = self._address(self.issuer or get_url(), _("This site's address"))
        self.site_key, self.app = (self.site_key or "").strip(), (self.app or "").strip()
        if self.site_key and not re.match(r"^pk_[A-Za-z0-9_-]{20,60}$", self.site_key):
            frappe.throw(_("The site key starts with pk_ : copy it again from the portal."))
        if self.app and not re.match(r"^[a-z0-9-]+/[a-z0-9-]+$", self.app):
            frappe.throw(_("The app looks like customer/app: copy it again from the portal."))
        if self.enabled and not (self.platform_url and self.site_key and self.app and self.public_key):
            frappe.throw(_("Fill in the three values from the portal and create the keys first."))

    def _address(self, value, label):
        value = (value or "").strip().rstrip("/").lower()
        if value and not ADDRESS.match(value):
            frappe.throw(_("{0}: an https address such as https://ai.example.com").format(label))
        return value

    @frappe.whitelist(methods=["POST"])
    def create_keys(self):
        """A new pair. The private key stays here, encrypted; only the public one is shown."""
        frappe.only_for("System Manager")
        self.private_key, self.public_key = passes.new_keys()
        self.save()

    @frappe.whitelist(methods=["POST"])
    def test_pass(self):
        """For the portal's "Check": names you, works for that check only."""
        frappe.only_for("System Manager")
        if not (self.public_key and self.app):
            frappe.throw(_("Create the keys and fill in the app first."))
        return passes.sign(
            self.get_password("private_key"), self.issuer, self.app + passes.CHECK_SUFFIX, frappe.session.user
        )
