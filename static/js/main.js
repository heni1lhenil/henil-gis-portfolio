
document.addEventListener("DOMContentLoaded", function () {

    // Mobile navigation
    const nav = document.querySelector("nav");

    const menuButton = document.querySelector(".menu-toggle");

    if (menuButton && nav) {
        menuButton.addEventListener("click", function () {
            nav.classList.toggle("open");
        });

        nav.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", function () {
                nav.classList.remove("open");
            });
        });
    }

    // Scroll reveal animation
    const revealElements = document.querySelectorAll(".reveal");

    if ("IntersectionObserver" in window) {

        const observer = new IntersectionObserver(function (entries) {

            entries.forEach(function (entry) {

                if (entry.isIntersecting) {

                    entry.target.classList.add("visible");

                    observer.unobserve(entry.target);

                }

            });

        }, {
            threshold: 0.12
        });

        revealElements.forEach(function (element) {
            observer.observe(element);
        });

    } else {

        revealElements.forEach(function (element) {
            element.classList.add("visible");
        });

    }

});
// ===== CLICKABLE INFORMATION POPUPS =====

document.querySelectorAll('[data-popup-title]').forEach(item => {
    item.addEventListener('click', () => {
        document.getElementById('modalTitle').textContent =
            item.dataset.popupTitle;

        document.getElementById('modalDescription').textContent =
            item.dataset.popupText || 'More information coming soon.';

        document.getElementById('infoModal').classList.add('active');
    });
});

function closeInfoModal() {
    document.getElementById('infoModal').classList.remove('active');
}

document.getElementById('modalClose')
    .addEventListener('click', closeInfoModal);

document.getElementById('infoModal')
    .addEventListener('click', function(event) {
        if (event.target === this) closeInfoModal();
    });

document.addEventListener('keydown', event => {
    if (event.key === 'Escape') closeInfoModal();
});


// MOBILE NAVIGATION TOGGLE

const menuToggle = document.getElementById("menuToggle");
const navigation = document.getElementById("nav");

if (menuToggle && navigation) {

    menuToggle.addEventListener("click", function () {

        const isOpen = navigation.classList.toggle("open");

        menuToggle.setAttribute("aria-expanded", isOpen);
        menuToggle.setAttribute(
            "aria-label",
            isOpen ? "Close navigation menu" : "Open navigation menu"
        );

    });

    navigation.querySelectorAll("a").forEach(link => {
        link.addEventListener("click", function () {
            navigation.classList.remove("open");
            menuToggle.setAttribute("aria-expanded", "false");
        });
    });
}
