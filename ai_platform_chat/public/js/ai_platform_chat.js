// Adds the AI Platform chat to the desk. The widget comes from the platform; it asks this site for
// a pass (get_token) when the person starts typing a question.
(function () {
	function start() {
		const chat = window.frappe && frappe.boot && frappe.boot.ai_platform_chat;
		if (!chat || document.getElementById("ai-platform-chat")) return;
		const tag = document.createElement("script");
		tag.id = "ai-platform-chat";
		tag.src = chat.src;
		tag.async = true;
		tag.dataset.tokenUrl = "/api/method/ai_platform_chat.api.get_token";
		tag.dataset.person = chat.person;
		document.head.appendChild(tag);
	}
	if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
	else start();
})();
