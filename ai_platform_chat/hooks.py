app_name = "ai_platform_chat"
app_title = "AI Platform Chat"
app_publisher = "Deliverydevs"
app_description = "The AI Platform assistant inside ERPNext, with a verified sign-in"
app_email = "hello@deliverydevs.com"
app_license = "mit"

# Adds one script tag, and only for people who may chat (see boot.py). Nothing else runs: no
# scheduler jobs, no document events, no database reads of business data.
app_include_js = "/assets/ai_platform_chat/js/ai_platform_chat.js"
extend_bootinfo = "ai_platform_chat.boot.extend"
