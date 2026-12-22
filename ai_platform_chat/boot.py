import frappe


def extend(bootinfo) -> None:
    """Tells the desk where the chat is, for people who may use it. Never in the way: any problem
    here only means no chat button."""
    try:
        from ai_platform_chat.api import SETTINGS, may_chat

        settings = frappe.get_cached_doc(SETTINGS)
        if may_chat(settings, frappe.session.user):
            bootinfo.ai_platform_chat = {
                "src": f"{settings.platform_url}/w/{settings.site_key}/widget.js",
                "person": frappe.session.user,
            }
    except Exception:
        frappe.logger("ai_platform_chat").warning("chat not offered", exc_info=True)
