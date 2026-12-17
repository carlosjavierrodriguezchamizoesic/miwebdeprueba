// Menú móvil
const menu = document.querySelector('.menu');
document.querySelector('.menu-btn').addEventListener('click', () => menu.classList.toggle('open'));
menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => menu.classList.remove('open')));

// Año del footer
document.getElementById('year').textContent = new Date().getFullYear();

// Animación al hacer scroll + contadores
const animateCounter = el => {
  const target = +el.dataset.target, step = Math.ceil(target / 60);
  let n = 0;
  const tick = () => { n = Math.min(n + step, target); el.textContent = n.toLocaleString('es-ES'); if (n < target) requestAnimationFrame(tick); };
  tick();
};
const io = new IntersectionObserver(entries => entries.forEach(e => {
  if (!e.isIntersecting) return;
  e.target.classList.add('visible');
  e.target.querySelectorAll('.counter').forEach(animateCounter);
  io.unobserve(e.target);
}), { threshold: 0.2 });
document.querySelectorAll('.section').forEach(s => { s.classList.add('reveal'); io.observe(s); });

// Validación del formulario (sin backend: conectar a tu servicio de email o CRM)
const form = document.getElementById('form');
const msg = document.getElementById('form-msg');
form.addEventListener('submit', e => {
  e.preventDefault();
  let ok = true;
  form.querySelectorAll('[required]').forEach(f => {
    const valid = f.checkValidity();
    f.classList.toggle('invalid', !valid);
    if (!valid) ok = false;
  });
  if (!ok) { msg.style.color = '#d33'; msg.textContent = 'Revisa los campos marcados.'; return; }
  msg.style.color = 'green';
  msg.textContent = '¡Gracias! Te llamaremos en unos minutos.';
  form.reset();
});

// Material: sombra en la barra al hacer scroll
const header = document.querySelector('.header');
addEventListener('scroll', () => header.classList.toggle('scrolled', scrollY > 0));

// Material: efecto ripple en botones
document.querySelectorAll('.btn').forEach(b => b.addEventListener('click', e => {
  const r = b.getBoundingClientRect(), s = Math.max(r.width, r.height);
  const span = document.createElement('span');
  span.className = 'ripple';
  span.style.cssText = `width:${s}px;height:${s}px;left:${e.clientX - r.left - s/2}px;top:${e.clientY - r.top - s/2}px`;
  b.appendChild(span);
  setTimeout(() => span.remove(), 500);
}));
