
function goFullscreen() {
  const el = document.documentElement.requestFullscreen();
  if (el.requestFullscreen) el.requestFullscreen();
  else if (el.webkitRequestFullscreen) el.webkitRequestFullscreen();
  else if (el.mozRequestFullScreen) el.mozRequestFullScreen();
}

// Modals
function openModal(id) {
  document.getElementById(id).classList.add('open');
}
function closeModal(id) {
  document.getElementById(id).classList.remove('open');
}
function saveModal(id, msg) {
  closeModal(id);
  showToast(msg);
}

document.getElementById("fileInput").addEventListener("change", function() {
    const fileName = this.files[0]?.name || "Hech qanday fayl tanlanmadi";
    document.getElementById("fileName").textContent = fileName;
});
// Toast
let toastTimer;
function showToast(msg) {
  const t = document.getElementById('toast');
  document.getElementById('toast-msg').textContent = msg;
  t.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => t.classList.remove('show'), 3000);
}

// Tabs
function filterTab(el, filter) {
  el.closest('.tabs').querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
  el.classList.add('active');
}

// Toggle
function toggleSwitch(el) {
  el.classList.toggle('active');
  showToast(el.classList.contains('active') ? 'Yoqildi ✓' : 'O\'chirildi');
}

// Filter students
function filterStudents(val) {
  const rows = document.querySelectorAll('#students-table tr');
  rows.forEach(r => {
    r.style.display = r.textContent.toLowerCase().includes(val.toLowerCase()) ? '' : 'none';
  });
}

// Animate progress bars on page load
setTimeout(() => {
  document.querySelectorAll('.prog-fill').forEach(el => {
    const w = el.style.width;
    el.style.width = '0';
    setTimeout(() => { el.style.width = w; }, 100);
  });
}, 300);
