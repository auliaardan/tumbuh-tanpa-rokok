(function(){
  const btn = document.getElementById('breathStart');
  if(!btn) return;

  const phaseEl = document.getElementById('breathPhase');
  const remainEl = document.getElementById('breathRemain');
  const barEl = document.getElementById('breathBar');

  let timer = null;
  let remain = 60;
  const phases = [
    { name: 'Tarik napas', sec: 4 },
    { name: 'Tahan', sec: 4 },
    { name: 'Hembuskan', sec: 4 },
    { name: 'Tahan', sec: 4 },
  ];

  function setBar(){
    if(!barEl) return;
    const pct = Math.max(0, Math.min(100, ((60 - remain) / 60) * 100));
    barEl.style.width = pct + '%';
  }

  function tick(){
    remain -= 1;
    if(remainEl) remainEl.textContent = String(remain);
    setBar();
    if(remain <= 0){
      stop();
      window.ttrToast('Bagus. Gelombangnya sudah lewat 🎈');
    }
  }

  function stop(){
    clearInterval(timer);
    timer = null;
    remain = 60;
    if(remainEl) remainEl.textContent = '60';
    if(phaseEl) phaseEl.textContent = 'Selesai';
    if(barEl) barEl.style.width = '100%';
    btn.disabled = false;
  }

  function runPhases(){
    let p = 0;
    let pRemain = phases[0].sec;
    if(phaseEl) phaseEl.textContent = phases[0].name;

    const phaseTimer = setInterval(() => {
      if(!timer){ clearInterval(phaseTimer); return; }
      pRemain -= 1;
      if(pRemain <= 0){
        p = (p + 1) % phases.length;
        pRemain = phases[p].sec;
        if(phaseEl) phaseEl.textContent = phases[p].name;
      }
    }, 1000);
  }

  btn.addEventListener('click', function(){
    if(timer) return;
    btn.disabled = true;
    remain = 60;
    if(barEl) barEl.style.width = '0%';
    if(remainEl) remainEl.textContent = '60';
    if(phaseEl) phaseEl.textContent = 'Tarik napas';

    timer = setInterval(tick, 1000);
    runPhases();
  });
})();