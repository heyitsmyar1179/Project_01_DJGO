// Project_01_DJGO — Main JS

// Mobile menu toggle
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');
if (hamburger && mobileMenu) {
  hamburger.addEventListener('click', () => {
    mobileMenu.classList.toggle('open');
  });
}

// Animate skill bars on scroll
function animateSkillBars() {
  const bars = document.querySelectorAll('.skill-bar');
  bars.forEach(bar => {
    const rect = bar.closest('.skill-card').getBoundingClientRect();
    if (rect.top < window.innerHeight - 60 && !bar.dataset.animated) {
      bar.style.width = bar.dataset.width;
      bar.dataset.animated = 'true';
    }
  });
}

window.addEventListener('scroll', animateSkillBars);
window.addEventListener('load', animateSkillBars);

// Auto-dismiss messages after 4s
document.querySelectorAll('.message').forEach(msg => {
  setTimeout(() => {
    msg.style.opacity = '0';
    msg.style.transform = 'translateX(20px)';
    msg.style.transition = 'all .4s ease';
    setTimeout(() => msg.remove(), 400);
  }, 4000);
});

// Fade-in on scroll for sections
const observer = new IntersectionObserver(
  entries => entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.style.opacity = '1';
      e.target.style.transform = 'translateY(0)';
    }
  }),
  { threshold: 0.1 }
);

document.querySelectorAll('.project-card, .skill-card, .timeline-item').forEach(el => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(20px)';
  el.style.transition = 'opacity .5s ease, transform .5s ease';
  observer.observe(el);
});
