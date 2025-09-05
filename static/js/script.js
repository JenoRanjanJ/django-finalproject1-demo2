document.addEventListener('DOMContentLoaded', function() {
    // Confirm delete actions
    const deleteLinks = document.querySelectorAll('.delete-link');
    deleteLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this review?')) {
                e.preventDefault();
            }
        });
    });

    // Auto-hide messages after 5 seconds
    const messages = document.querySelectorAll('.alert');
    messages.forEach(message => {
        setTimeout(() => {
            message.style.opacity = '0';
            setTimeout(() => message.remove(), 600);
        }, 5000);
    });

    // Star rating interaction for forms
    const ratingInputs = document.querySelectorAll('input[name="rating"]');
    const ratingLabels = document.querySelectorAll('label[for^="id_rating"]');
    
    if (ratingInputs.length && ratingLabels.length) {
        ratingLabels.forEach(label => {
            label.addEventListener('mouseenter', function() {
                const value = this.getAttribute('for').split('_')[2];
                highlightStars(value);
            });
            
            label.addEventListener('mouseleave', function() {
                const checkedInput = document.querySelector('input[name="rating"]:checked');
                if (checkedInput) {
                    highlightStars(checkedInput.value);
                } else {
                    resetStars();
                }
            });
            
            label.addEventListener('click', function() {
                const value = this.getAttribute('for').split('_')[2];
                highlightStars(value);
            });
        });
        
        function highlightStars(value) {
            ratingLabels.forEach(label => {
                const starValue = label.getAttribute('for').split('_')[2];
                if (starValue <= value) {
                    label.classList.add('highlighted');
                } else {
                    label.classList.remove('highlighted');
                }
            });
        }
        
        function resetStars() {
            ratingLabels.forEach(label => {
                label.classList.remove('highlighted');
            });
        }
        
        // Initialize with checked value if exists
        const checkedInput = document.querySelector('input[name="rating"]:checked');
        if (checkedInput) {
            highlightStars(checkedInput.value);
        }
    }
});