// Preview the chosen image before it is uploaded
const fileInput = document.getElementById("id_profile_picture");
const avatar = document.getElementById("avatar");
const saveBtn = document.getElementById("save-btn");

if (fileInput) {
    fileInput.addEventListener("change", function () {
        const file = this.files[0];
        if (!file) return;

        const reader = new FileReader();
        reader.onload = function (e) {
            avatar.src = e.target.result;
        };
        reader.readAsDataURL(file);
        saveBtn.hidden = false;
    });
}

// Fade out flash messages after a few seconds
document.querySelectorAll(".msg").forEach(function (el) {
    setTimeout(function () {
        el.style.opacity = "0";
    }, 4000);
});
