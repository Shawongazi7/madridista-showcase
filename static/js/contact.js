// Contact Form Validation and Submission
document.addEventListener('DOMContentLoaded', function() {
  const contactForm = document.getElementById('contactForm');
  const submitButton = document.getElementById('submitButton');
  const successMessage = document.getElementById('submitSuccessMessage');
  const errorMessage = document.getElementById('submitErrorMessage');

  if (contactForm) {
    // Form validation
    contactForm.addEventListener('submit', function(event) {
      event.preventDefault();
      
      // Reset messages
      successMessage.classList.add('d-none');
      errorMessage.classList.add('d-none');
      
      // Get form values
      const name = document.getElementById('name').value.trim();
      const email = document.getElementById('email').value.trim();
      const subject = document.getElementById('subject').value.trim();
      const message = document.getElementById('message').value.trim();
      const privacyChecked = document.getElementById('privacyPolicy').checked;
      
      // Validate form
      let isValid = true;
      
      if (!name) {
        document.getElementById('name').classList.add('is-invalid');
        isValid = false;
      } else {
        document.getElementById('name').classList.remove('is-invalid');
      }
      
      if (!email || !isValidEmail(email)) {
        document.getElementById('email').classList.add('is-invalid');
        isValid = false;
      } else {
        document.getElementById('email').classList.remove('is-invalid');
      }
      
      if (!subject) {
        document.getElementById('subject').classList.add('is-invalid');
        isValid = false;
      } else {
        document.getElementById('subject').classList.remove('is-invalid');
      }
      
      if (!message) {
        document.getElementById('message').classList.add('is-invalid');
        isValid = false;
      } else {
        document.getElementById('message').classList.remove('is-invalid');
      }
      
      if (!privacyChecked) {
        document.getElementById('privacyPolicy').classList.add('is-invalid');
        isValid = false;
      } else {
        document.getElementById('privacyPolicy').classList.remove('is-invalid');
      }
      
      // If form is valid, submit it
      if (isValid) {
        // Disable the button during submission
        submitButton.disabled = true;
        submitButton.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Sending...';

        contactForm.submit();
      }
    });
    
    // Reset validation on input
    const formInputs = contactForm.querySelectorAll('input, textarea');
    formInputs.forEach(input => {
      input.addEventListener('input', function() {
        this.classList.remove('is-invalid');
      });
    });
  }
  
  // Additional animations for contact items
  const contactItems = document.querySelectorAll('.contact-item');
  contactItems.forEach((item, index) => {
    setTimeout(() => {
      item.classList.add('fade-in');
    }, 200 * index);
  });
  
  // Accordion animation
  const accordionItems = document.querySelectorAll('.accordion-item');
  accordionItems.forEach((item, index) => {
    setTimeout(() => {
      item.classList.add('fade-in');
    }, 100 * index);
  });
});

// Helper function to validate email
function isValidEmail(email) {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
}

// Add subtle hover effects to social icons
document.addEventListener('DOMContentLoaded', function() {
  const socialIcons = document.querySelectorAll('.social-icon-large');
  
  socialIcons.forEach(icon => {
    icon.addEventListener('mouseenter', function() {
      this.style.transform = 'translateY(-5px)';
    });
    
    icon.addEventListener('mouseleave', function() {
      this.style.transform = 'translateY(0)';
    });
  });
});