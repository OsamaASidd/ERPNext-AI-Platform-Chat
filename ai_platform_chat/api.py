import frappe
from frappe import _

from ai_platform_chat import passes

SETTINGS = "AI Platform Chat Settings"


def may_chat(settings, person: str) -> bool:
    """Staff only: a person signed in to the desk, with one of the chosen roles (none = all).
    Website users (customer and supplier portal accounts) never."""
    if not settings.enabled or person in ("", "Guest"):
        return False
    if frappe.get_cached_value("User", person, "user_type") != "System User":
        return False
    roles = {row.role for row in settings.roles}
    return not roles or bool(roles & set(frappe.get_roles(person)))


@frappe.whitelist(methods=["POST"])
def get_token() -> dict:
    """A one-minute, one-use pass for the person signed in here. It takes no arguments: nobody
    can ask for somebody else's."""
    settings = frappe.get_cached_doc(SETTINGS)
    person = frappe.session.user
    if not may_chat(settings, person):
        frappe.throw(_("You may not use the assistant."), frappe.PermissionError)
    token = passes.sign(settings.get_password("private_key"), settings.issuer, settings.app, person)
    return {"token": token, "expires_in": passes.SECONDS}
