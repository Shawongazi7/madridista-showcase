document.addEventListener('DOMContentLoaded', function() {
    // Get all filter buttons and player cards
    const filterButtons = document.querySelectorAll('[data-filter]');
    const playerCards = document.querySelectorAll('[data-era]');

    // Add click event listeners to filter buttons
    filterButtons.forEach(button => {
        button.addEventListener('click', function() {
            // Remove active class from all buttons
            filterButtons.forEach(btn => btn.classList.remove('active'));
            
            // Add active class to clicked button
            this.classList.add('active');
            
            const filterValue = this.getAttribute('data-filter');
            
            // Show/hide player cards based on filter
            playerCards.forEach(card => {
                if (filterValue === 'all' || card.getAttribute('data-era') === filterValue) {
                    card.style.display = 'block';
                    // Add fade-in animation
                    card.style.opacity = '0';
                    setTimeout(() => {
                        card.style.opacity = '1';
                        card.style.transition = 'opacity 0.3s ease-in-out';
                    }, 50);
                } else {
                    card.style.display = 'none';
                }
            });
        });
    });

    // Set "All Eras" as default active filter
    document.querySelector('[data-filter="all"]').classList.add('active');

    // Add hover effects to player cards
    playerCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.querySelector('.card').style.transform = 'translateY(-10px)';
            this.querySelector('.card').style.transition = 'transform 0.3s ease-in-out';
        });

        card.addEventListener('mouseleave', function() {
            this.querySelector('.card').style.transform = 'translateY(0)';
        });
    });
}); 