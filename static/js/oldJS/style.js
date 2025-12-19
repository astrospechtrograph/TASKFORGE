document.addEventListener('DOMContentLoaded', () => {
    const currentPath = window.location.pathname;

    const navLinksEl = document.querySelectorAll('.main-aside-nav__list-link');

    navLinksEl.forEach(link => {
        const linkPath = link.getAttribute('href');

        if (currentPath.indexOf(linkPath) !== -1) {
            link.classList.add('active-link');
        }
    });
});