"use strict";

// The browser opens and closes the submenu itself. This adds the other ways to close it.
const submenu = document.querySelector(".submenu");

document.addEventListener("click", (event) => {
    if (!submenu.contains(event.target)) {
        submenu.open = false;
    }
});

document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && submenu.open) {
        submenu.open = false;
        submenu.querySelector("summary").focus();
    }
});
