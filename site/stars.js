
(function(){var c=document.getElementById('stars');if(!c)return;var x=c.getContext('2d');var stars=[];
function size(){c.width=c.offsetWidth*devicePixelRatio;c.height=c.offsetHeight*devicePixelRatio;stars=[];for(var i=0;i<160;i++)stars.push({x:Math.random()*c.width,y:Math.random()*c.height,r:Math.random()*1.6+.3,p:Math.random()*6.28});}
size();addEventListener('resize',size);var t=0;(function loop(){t+=.016;x.clearRect(0,0,c.width,c.height);stars.forEach(function(s){var a=.35+.65*Math.abs(Math.sin(t+s.p));x.globalAlpha=a;x.fillStyle='#FFE9B0';x.beginPath();x.arc(s.x,s.y,s.r*devicePixelRatio,0,6.29);x.fill();});x.globalAlpha=1;requestAnimationFrame(loop);})();})();
