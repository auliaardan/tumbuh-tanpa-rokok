(function(){
  function fire(){
    const n = 28;
    const container = document.createElement('div');
    container.style.position = 'fixed';
    container.style.left = 0;
    container.style.top = 0;
    container.style.width = '100%';
    container.style.height = '100%';
    container.style.pointerEvents = 'none';
    container.style.zIndex = 2000;

    for(let i=0;i<n;i++){
      const p = document.createElement('div');
      p.style.position = 'absolute';
      p.style.width = '10px';
      p.style.height = '14px';
      p.style.left = Math.random()*100 + '%';
      p.style.top = '-20px';
      p.style.opacity = 0.9;
      p.style.transform = 'rotate(' + (Math.random()*180) + 'deg)';
      p.style.background = 'hsl(' + Math.floor(Math.random()*360) + ',80%,60%)';
      p.style.borderRadius = '2px';
      p.style.animation = 'ttrConfettiFall 1200ms ease-out forwards';
      p.style.animationDelay = (Math.random()*120) + 'ms';
      container.appendChild(p);
    }

    const style = document.createElement('style');
    style.textContent = `@keyframes ttrConfettiFall{
      to{ transform: translateY(110vh) rotate(360deg); opacity: 0.2; }
    }`;
    document.head.appendChild(style);
    document.body.appendChild(container);

    setTimeout(() => { container.remove(); style.remove(); }, 1500);
  }

  window.ttrConfetti = fire;
})();