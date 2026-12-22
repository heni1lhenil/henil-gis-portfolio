
document.addEventListener("DOMContentLoaded", function () {

    // =====================================
    // MOBILE NAVIGATION - SINGLE CLICK HANDLER
    // =====================================

    const menuButton = document.getElementById("menuToggle");
    const nav = document.getElementById("nav");

    if (menuButton && nav) {

        menuButton.addEventListener("click", function (event) {
            event.preventDefault();
            event.stopPropagation();

            const isOpen = nav.classList.toggle("open");

            menuButton.setAttribute("aria-expanded", isOpen);
            menuButton.setAttribute(
                "aria-label",
                isOpen ? "Close navigation menu" : "Open navigation menu"
            );
        });

        // Close menu after selecting a navigation link
        nav.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", function () {
                nav.classList.remove("open");
                menuButton.setAttribute("aria-expanded", "false");
            });
        });

        // Close menu when clicking outside
        document.addEventListener("click", function (event) {
            if (
                nav.classList.contains("open") &&
                !nav.contains(event.target) &&
                !menuButton.contains(event.target)
            ) {
                nav.classList.remove("open");
                menuButton.setAttribute("aria-expanded", "false");
            }
        });

    }

    // =====================================
    // SCROLL REVEAL ANIMATION
    // =====================================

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

    // =====================================
    // PROJECT INFORMATION POPUPS
    // =====================================

    const modal = document.getElementById("infoModal");
    const modalClose = document.getElementById("modalClose");
    const modalTitle = document.getElementById("modalTitle");
    const modalDescription = document.getElementById("modalDescription");

    document.addEventListener("click", function (event) {

        const project = event.target.closest("[data-popup-title]");

        if (!project || !modal) return;

        if (modalTitle) {
            modalTitle.textContent = project.dataset.popupTitle;
        }

        if (modalDescription) {
            modalDescription.textContent =
                project.dataset.popupText || "More information coming soon.";
        }

        modal.classList.add("active");

    });

    function closeInfoModal() {
        if (modal) {
            modal.classList.remove("active");
        }
    }

    if (modalClose) {
        modalClose.addEventListener("click", closeInfoModal);
    }

    if (modal) {
        modal.addEventListener("click", function (event) {
            if (event.target === modal) {
                closeInfoModal();
            }
        });
    }

    document.addEventListener("keydown", function (event) {
        if (event.key === "Escape") {
            closeInfoModal();
        }
    });

});
