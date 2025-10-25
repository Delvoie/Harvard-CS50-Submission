// JavaScript for interactive features

// Wait for DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
    
    // Feature 1: Welcome button with alert
    const welcomeBtn = document.getElementById('welcomeBtn');
    if (welcomeBtn) {
        welcomeBtn.addEventListener('click', function() {
            const messages = [
                "Thanks for visiting my portfolio! 🎉",
                "I hope you enjoy exploring my work! 🚀",
                "Feel free to reach out anytime! 💼",
                "Let's build something amazing together! 💡"
            ];
            const randomMessage = messages[Math.floor(Math.random() * messages.length)];
            alert(randomMessage);
        });
    }

    // Feature 2: Project counter
    const countBtn = document.getElementById('countBtn');
    const projectCount = document.getElementById('projectCount');
    if (countBtn && projectCount) {
        let count = 0;
        countBtn.addEventListener('click', function() {
            count++;
            const totalProjects = 4;
            projectCount.textContent = `I have completed ${totalProjects} major projects!`;
            projectCount.style.color = '#667eea';
            projectCount.classList.add('animated');
        });
    }

    // Feature 3: Form validation and submission
    const contactForm = document.getElementById('contactForm');
    const formMessage = document.getElementById('formMessage');
    if (contactForm) {
        contactForm.addEventListener('submit', function(event) {
            event.preventDefault();
            event.stopPropagation();

            if (contactForm.checkValidity()) {
                const name = document.getElementById('name').value;
                const email = document.getElementById('email').value;
                const subject = document.getElementById('subject').value;
                const message = document.getElementById('message').value;

                // Show success message
                formMessage.innerHTML = `
                    <div class="alert alert-success alert-dismissible fade show" role="alert">
                        <strong>Success!</strong> Thank you ${name} for your message! 
                        I'll get back to you at ${email} soon.
                        <button type="button" class="close" data-dismiss="alert" aria-label="Close">
                            <span aria-hidden="true">&times;</span>
                        </button>
                    </div>
                `;

                // Reset form
                contactForm.reset();
                contactForm.classList.remove('was-validated');
            } else {
                formMessage.innerHTML = `
                    <div class="alert alert-danger alert-dismissible fade show" role="alert">
                        <strong>Error!</strong> Please fill in all required fields correctly.
                        <button type="button" class="close" data-dismiss="alert" aria-label="Close">
                            <span aria-hidden="true">&times;</span>
                        </button>
                    </div>
                `;
            }

            contactForm.classList.add('was-validated');
        });
    }

    // Feature 4: Last updated timestamp (recurring interval)
    const lastUpdated = document.getElementById('lastUpdated');
    if (lastUpdated) {
        function updateTime() {
            const now = new Date();
            const options = { 
                year: 'numeric', 
                month: 'long', 
                day: 'numeric', 
                hour: '2-digit', 
                minute: '2-digit' 
            };
            lastUpdated.textContent = `Last updated: ${now.toLocaleDateString('en-US', options)}`;
        }
        
        updateTime();
        // Update time every minute
        setInterval(updateTime, 60000);
    }

    // Feature 5: Interactive card hover effects
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.borderColor = '#667eea';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.borderColor = '';
        });
    });

    // Feature 6: Smooth scroll for navigation
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            // Only prevent default for same-page links
            if (this.getAttribute('href').startsWith('#')) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth' });
                }
            }
        });
    });

    // Feature 7: Button click counter with feedback
    let buttonClicks = 0;
    document.querySelectorAll('.btn').forEach(button => {
        button.addEventListener('click', function() {
            buttonClicks++;
            console.log(`Total button clicks: ${buttonClicks}`);
        });
    });

    // Feature 8: Dynamic greeting based on time of day
    const heroSection = document.querySelector('.hero-section');
    if (heroSection) {
        const hour = new Date().getHours();
        let greeting = '';
        
        if (hour < 12) {
            greeting = '🌅 Good Morning!';
        } else if (hour < 18) {
            greeting = '☀️ Good Afternoon!';
        } else {
            greeting = '🌙 Good Evening!';
        }
        
        // Add greeting to hero section if it exists
        const leadElement = heroSection.querySelector('.lead');
        if (leadElement && leadElement.textContent) {
            leadElement.textContent = greeting + ' ' + leadElement.textContent;
        }
    }
});
