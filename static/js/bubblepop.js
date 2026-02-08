(function(){
  const btn = document.getElementById('bubbleStart');
  const area = document.getElementById('bubbleArea');
  const remainEl = document.getElementById('bubbleRemain');
  if(!btn || !area) return;

  let running = false;
  let remain = 20;
  let interval = null;

  function rand(min,max){ return Math.floor(Math.random()*(max-min+1))+min; }

  function spawn(){
    const b = document.createElement('div');
    b.className = 'ttr-bubble';
    b.style.left = rand(0, Math.max(0, area.clientWidth - 44)) + 'px';
    b.style.top = rand(40, Math.max(60, area.clientHeight - 44)) + 'px';
    b.addEventListener('click', () => {
      b.remove();
    });
    area.appendChild(b);
    setTimeout(() => b.remove(), 2400);
  }

  function stop(){
    running = false;
    btn.disabled = false;
    clearInterval(interval);
    interval = null;
    remain = 20;
    if(remainEl) remainEl.textContent = '20';
    window.ttrToast('Nice. Kamu baru saja melatih “tunda impuls”.');
  }

  btn.addEventListener('click', () => {
    if(running) return;
    running = true;
    btn.disabled = true;
    area.innerHTML = '';
    remain = 20;
    if(remainEl) remainEl.textContent = '20';

    interval = setInterval(() => {
      remain -= 1;
      if(remainEl) remainEl.textContent = String(remain);
      for(let i=0;i<rand(3,6);i++) spawn();
      if(remain <= 0) stop();
    }, 1000);
  });
})();