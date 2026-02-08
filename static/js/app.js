(function(){
  function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
    return '';
  }

  function showToast(message){
    const el = document.getElementById('ttrToast');
    if(!el) return;
    if(message){
      const body = el.querySelector('.toast-body');
      if(body) body.textContent = message;
    }
    const t = bootstrap.Toast.getOrCreateInstance(el, { delay: 2500 });
    t.show();
  }
  window.ttrToast = showToast;

  // HTMX: attach CSRF header automatically
  document.body.addEventListener('htmx:configRequest', function(evt){
    const csrf = getCookie('csrftoken');
    if(csrf) evt.detail.headers['X-CSRFToken'] = csrf;
  });

  // HX-Trigger events from server
  document.body.addEventListener('ttrToast', function(){ showToast('Tersimpan ✅'); });
  document.body.addEventListener('ttrConfetti', function(){ if(window.ttrConfetti) window.ttrConfetti(); });

  // htmx error -> toast
  document.body.addEventListener('htmx:responseError', function(){ showToast('Ups, ada yang belum lengkap.'); });
})();