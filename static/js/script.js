document.addEventListener('DOMContentLoaded', function() {
    const themeToggle = document.getElementById('theme-toggle');
    const body = document.body;

    // Check for saved theme preference
    if (localStorage.getItem('theme') === 'dark') {
        body.classList.add('dark-mode');
        themeToggle.textContent = 'Mode Terang';
    } else {
        themeToggle.textContent = 'Mode Gelap';
    }

    themeToggle.addEventListener('click', () => {
        body.classList.toggle('dark-mode');
        if (body.classList.contains('dark-mode')) {
            themeToggle.textContent = 'Mode Terang';
            localStorage.setItem('theme', 'dark');
        } else {
            themeToggle.textContent = 'Mode Gelap';
            localStorage.setItem('theme', 'light');
        }
    });

    // Optional: add some dynamic text for fun
    const headerTitle = document.querySelector('header h1');
    if (headerTitle) {
        headerTitle.addEventListener('mouseover', () => {
            headerTitle.style.color = 'var(--accent-color)';
            headerTitle.style.transform = 'scale(1.02)';
            headerTitle.style.transition = 'all 0.3s ease';
        });
        headerTitle.addEventListener('mouseout', () => {
            headerTitle.style.color = 'white';
            headerTitle.style.transform = 'scale(1)';
        });
    }
});