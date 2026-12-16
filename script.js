// Shared navigation and audio controls. Media plays only after user action.
document.querySelectorAll('.main-nav a').forEach(link => {
  if (location.pathname === new URL(link.href).pathname) link.setAttribute('aria-current', 'page');
});
const tracks = [...document.querySelectorAll('.track-row audio')];
const buttons = [...document.querySelectorAll('.track-play')];
function syncButtons() {
  buttons.forEach(button => {
    const audio = document.getElementById(button.dataset.audio);
    const playing = audio && !audio.paused && !audio.ended;
    button.textContent = playing ? 'PAUSA' : 'PLAY';
    button.setAttribute('aria-pressed', String(!!playing));
    const title = button.closest('.track-row').querySelector('.track-title').textContent.trim();
    button.setAttribute('aria-label', `${playing ? 'Pausar' : 'Reproducir'} ${title}`);
  });
}
tracks.forEach(audio => {
  audio.addEventListener('play', () => {
    tracks.forEach(other => { if (other !== audio) other.pause(); });
    syncButtons();
  });
  ['pause', 'ended'].forEach(event => audio.addEventListener(event, syncButtons));
  audio.addEventListener('error', () => {
    const row = audio.closest('.track-row');
    if (!row.querySelector('.track-error')) {
      const error = document.createElement('p');
      error.className = 'track-error'; error.setAttribute('role', 'status');
      error.textContent = 'No se pudo cargar el audio. Recarga la página para volver a intentarlo.';
      row.append(error);
    }
    syncButtons();
  });
});
buttons.forEach(button => button.addEventListener('click', async () => {
  const audio = document.getElementById(button.dataset.audio);
  if (!audio) return;
  if (!audio.paused) { audio.pause(); return; }
  try { await audio.play(); } catch { syncButtons(); }
}));
syncButtons();
