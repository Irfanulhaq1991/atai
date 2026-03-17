let lastMnu = null
document.querySelectorAll('.category-toggle').forEach(toggle => {
    toggle.onclick = function () {
      const submenu = this.nextElementSibling;

        document.querySelectorAll('.submenu.visible').forEach(menu => {
            if (menu !== submenu) {
                menu.classList.remove('visible');
            }
        });

        submenu.classList.toggle('visible');
    };
});
