frappe.ui.form.on("AI Platform Chat Settings", {
	refresh(frm) {
		frm.add_custom_button(frm.doc.public_key ? __("Create new keys") : __("Create keys"), () => {
			const run = () => frm.call("create_keys").then(() => frm.reload_doc());
			if (!frm.doc.public_key) return run();
			frappe.confirm(
				__("Nobody can chat until the new public key is saved in the AI platform's portal. Continue?"),
				run
			);
		});
		if (frm.doc.public_key && frm.doc.app) {
			frm.add_custom_button(__("Make a test pass"), () =>
				frm.call("test_pass").then((r) => {
					frappe.utils.copy_to_clipboard(r.message);
					frappe.msgprint(
						__("Paste this in the portal (Apps, Verified sign-in, Check) within one minute.") +
							`<pre style="white-space:pre-wrap;word-break:break-all">${frappe.utils.escape_html(r.message)}</pre>`,
						__("Test pass")
					);
				})
			);
		}
	},
});
