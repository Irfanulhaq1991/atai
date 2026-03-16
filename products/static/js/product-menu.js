let lastMnu = null
document.querySelectorAll('.category-toggle').forEach(toggle => {
    toggle.onclick = function () {
        const currentSubmenu = this.nextElementSibling;
        lastMnu?.classList.remove('visible');
        currentSubmenu.classList.toggle('visible');
        lastMnu = currentSubmenu.classList.contains('visible') ? currentSubmenu : null;
    };
});
