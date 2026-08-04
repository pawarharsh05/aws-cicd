const form = document.getElementById('contactForm');
const status = document.getElementById('formStatus');
const revealElements = document.querySelectorAll('.reveal');

const revealOnScroll = () => {
  revealElements.forEach((element) => {
    const elementTop = element.getBoundingClientRect().top;
    if (elementTop < window.innerHeight - 80) {
      element.classList.add('is-visible');
    }
  });
};

window.addEventListener('scroll', revealOnScroll, { passive: true });
window.addEventListener('load', revealOnScroll);

if (form && status) {
  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    const name = new FormData(form).get('name')?.toString().trim() || 'there';

    status.textContent = 'Sending your message...';
    status.style.color = '#67e8f9';

    try {
      const response = await fetch(form.action, {
        method: form.method,
        body: new FormData(form),
        headers: { Accept: 'application/json' }
      });

      if (response.ok) {
        status.textContent = `Thanks, ${name}! Your message has been sent.`;
        status.style.color = '#67e8f9';
        form.reset();
      } else {
        throw new Error('Submission failed');
      }
    } catch (error) {
      status.textContent = 'Something went wrong. Please email me directly instead.';
      status.style.color = '#fda4af';
    }
  });
}

