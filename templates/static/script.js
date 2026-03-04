document.addEventListener("DOMContentLoaded", function () {
    const textarea = document.querySelector("textarea");
    const counter = document.createElement("p");
    textarea.after(counter);

    textarea.addEventListener("input", function () {
        let words = textarea.value.trim().split(/\s+/).length;
        counter.textContent = "Word count: " + words;
    });
});