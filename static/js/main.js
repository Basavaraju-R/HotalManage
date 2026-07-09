/* ============================================================
   PMS SAAS — Global JavaScript
   ============================================================ */

document.addEventListener('DOMContentLoaded', function () {

  /* ── AUTO-DISMISS ALERTS ── */
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      alert.style.animation = 'slideInRight 0.3s ease reverse';
      setTimeout(function () { alert.remove(); }, 300);
    }, 5000);
  });

  /* ── ALERT CLOSE BUTTONS ── */
  document.querySelectorAll('.alert-close').forEach(function (btn) {
    btn.addEventListener('click', function () {
      const alert = btn.closest('.alert');
      if (alert) {
        alert.style.opacity = '0';
        alert.style.transform = 'translateX(100%)';
        alert.style.transition = 'all 0.3s ease';
        setTimeout(function () { alert.remove(); }, 300);
      }
    });
  });

  /* ── MOBILE SIDEBAR TOGGLE ── */
  const sidebarToggle = document.getElementById('sidebar-toggle');
  const sidebar = document.querySelector('.sidebar');
  if (sidebarToggle && sidebar) {
    sidebarToggle.addEventListener('click', function () {
      sidebar.classList.toggle('open');
    });
  }

  /* ── ACTIVE NAV ITEM ── */
  const currentPath = window.location.pathname;
  document.querySelectorAll('.nav-item').forEach(function (item) {
    const href = item.getAttribute('href');
    if (href && currentPath.startsWith(href) && href !== '/') {
      item.classList.add('active');
    } else if (href === '/' && currentPath === '/') {
      item.classList.add('active');
    }
  });

  /* ── CONFIRM DELETE ── */
  document.querySelectorAll('[data-confirm]').forEach(function (el) {
    el.addEventListener('click', function (e) {
      const msg = el.getAttribute('data-confirm') || 'Are you sure?';
      if (!confirm(msg)) {
        e.preventDefault();
      }
    });
  });

  /* ── PROGRESS BAR ANIMATION ── */
  document.querySelectorAll('.progress-bar[data-value]').forEach(function (bar) {
    const value = bar.getAttribute('data-value');
    setTimeout(function () {
      bar.style.width = value + '%';
    }, 200);
  });

  /* ── PROGRESS RING (SVG) ── */
  document.querySelectorAll('.metric-ring[data-pct]').forEach(function (ring) {
    const pct = parseFloat(ring.getAttribute('data-pct')) || 0;
    const circle = ring.querySelector('.ring-progress');
    if (circle) {
      const r = circle.getAttribute('r') || 44;
      const circumference = 2 * Math.PI * r;
      circle.style.strokeDasharray = circumference;
      circle.style.strokeDashoffset = circumference;
      setTimeout(function () {
        const offset = circumference - (pct / 100) * circumference;
        circle.style.transition = 'stroke-dashoffset 1s ease';
        circle.style.strokeDashoffset = offset;
      }, 400);
    }
  });

  /* ── TOOLTIPS (title -> data-tooltip) ── */
  document.querySelectorAll('[title]').forEach(function (el) {
    if (!el.getAttribute('data-tooltip')) {
      el.setAttribute('data-tooltip', el.getAttribute('title'));
      el.removeAttribute('title');
    }
  });

  /* ── TABLE SEARCH FILTER ── */
  const tableSearch = document.getElementById('table-search');
  if (tableSearch) {
    const table = document.getElementById('searchable-table');
    if (table) {
      tableSearch.addEventListener('input', function () {
        const term = tableSearch.value.toLowerCase();
        table.querySelectorAll('tbody tr').forEach(function (row) {
          row.style.display = row.textContent.toLowerCase().includes(term) ? '' : 'none';
        });
      });
    }
  }

  /* ── LIVE CLOCK ── */
  const clock = document.getElementById('live-clock');
  if (clock) {
    function updateClock() {
      const now = new Date();
      clock.textContent = now.toLocaleTimeString('en-IN', { hour: '2-digit', minute: '2-digit' });
    }
    updateClock();
    setInterval(updateClock, 1000);
  }

  /* ── CLOSE SIDEBAR ON OUTSIDE CLICK (MOBILE) ── */
  document.addEventListener('click', function (e) {
    if (window.innerWidth <= 768) {
      const sidebar = document.querySelector('.sidebar');
      const toggle = document.getElementById('sidebar-toggle');
      if (sidebar && sidebar.classList.contains('open')) {
        if (!sidebar.contains(e.target) && e.target !== toggle) {
          sidebar.classList.remove('open');
        }
      }
    }
  });

  /* ── SMOOTH COUNTER ANIMATION ── */
  document.querySelectorAll('.counter-animate').forEach(function (el) {
    const target = parseFloat(el.getAttribute('data-target')) || 0;
    const duration = 1000;
    const step = target / (duration / 16);
    let current = 0;
    const timer = setInterval(function () {
      current += step;
      if (current >= target) {
        current = target;
        clearInterval(timer);
      }
      el.textContent = Number.isInteger(target) ? Math.floor(current) : current.toFixed(1);
    }, 16);
  });

  /* ── FORM AUTO SUBMIT ON SELECT CHANGE ── */
  document.querySelectorAll('[data-auto-submit]').forEach(function (sel) {
    sel.addEventListener('change', function () {
      const form = sel.closest('form');
      if (form) form.submit();
    });
  });

});
