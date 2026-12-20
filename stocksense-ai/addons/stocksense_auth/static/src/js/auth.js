/** @odoo-module **/
document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".ss-password-toggle").forEach((button) => {
        button.addEventListener("click", () => {
            const input = document.getElementById(button.dataset.target);
            if (!input) {
                return;
            }
            input.type = input.type === "password" ? "text" : "password";
            button.textContent = input.type === "password" ? "Show" : "Hide";
        });
    });
});
