/* CE-BREAKER-ENCOUNTER runtime v1: optional, harmless catalog flyby. */
(function () {
  "use strict";
  function intersection(x0, y0, x1, y1, x, y, r) {
    var dx=x1-x0, dy=y1-y0, ox=x0-x, oy=y0-y;
    var c=ox*ox+oy*oy-r*r, a=dx*dx+dy*dy;
    if (c<=0) return 0;
    if (a<=0) return null;
    var b=ox*dx+oy*dy, d=b*b-a*c;
    if (d<0) return null;
    var t=(-b-Math.sqrt(d))/a;
    return t>=0 && t<=1 ? t : null;
  }

  function create(ctx, data) {
    var g=ctx.g, W=ctx.W, H=ctx.H, name=data.names[ctx.lang]||data.names.en;
    var labels={
      en:{entered:" crossing the playfield.", hit:" split into debris; the shot ricocheted.", shard:"Debris redirected the shot."},
      vi:{entered:" đang bay ngang sân chơi.", hit:" tách thành mảnh nhỏ; viên đạn đổi hướng.", shard:"Mảnh đá làm viên đạn đổi hướng."},
      fr:{entered:" traverse la zone de jeu.", hit:" se fragmente et le tir ricoche.", shard:"Un fragment fait ricocher le tir."}
    };
    var words=labels[ctx.lang]||labels.en;
    var active=null, debris=[], next=3.7, pass=0, activeTime=0, live=null;
    var verts=[0.95,0.79,0.98,0.79,0.90,1,0.79,0.93,0.8];
    function say(s) { if (live) live.textContent=s; }
    function start() {
      active=null; debris=[]; next=3.7; pass=0; activeTime=0;
      live=document.createElement("div");
      live.setAttribute("role","status");
      live.setAttribute("aria-live","polite");
      live.setAttribute("aria-atomic","true");
      live.style.cssText="position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap";
      ctx.dom.appendChild(live);
    }
    function update(dt) {
      activeTime+=dt;
      if (!active && activeTime>=next) {
        var dir=pass%2===0?1:-1;
        active={ x:dir>0?-31:W+31, y:H*(pass%2===0?0.51:0.59), r:25,
          vx:dir*116, vy:0, a:dir*0.35, spin:dir*2.1, shown:false, shard:false };
        pass++;
        next=activeTime+19;
      }
      if (active) {
        active.x+=active.vx*dt;
        active.a+=active.spin*dt;
        if (!active.shown && active.x>active.r && active.x<W-active.r) {
          active.shown=true;
          say(name+words.entered);
        }
        if (active.x<-40 || active.x>W+40) active=null;
      }
      for (var i=debris.length-1;i>=0;i--) {
        var p=debris[i];
        p.x+=p.vx*dt; p.y+=p.vy*dt; p.a+=p.spin*dt;
        p.life-=dt;
        if (p.life<=0 || p.x<-24 || p.x>W+24) debris.splice(i,1);
      }
    }
    function strike(b) {
      // Every shot has at most one bank. The original enemy hit takes precedence.
      if (b.banked) return false;
      var targets=debris.slice();
      if (active && active.shown) targets.push(active);
      var best=null, tBest=2;
      for (var i=0;i<targets.length;i++) {
        var o=targets[i];
        var t=intersection(b.lastX,b.lastY,b.x,b.y,o.x,o.y,b.r+o.r);
        if (t!==null && t<tBest) { best=o;tBest=t; }
      }
      if (!best) return false;
      var atX=b.lastX+(b.x-b.lastX)*tBest, atY=b.lastY+(b.y-b.lastY)*tBest;
      var side=(Math.abs(atX-best.x)>4 ? atX-best.x : best.vx)<0 ? -1 : 1;
      // An illustrated bank, not a physical prediction. Keep it travelling
      // away from Earth. Opposite halves bank in opposite directions.
      var degrees=(30+Math.min(22,Math.abs(atX-best.x)*0.85))*Math.PI/180;
      var speed=535;
      b.vx=side*Math.sin(degrees)*speed;
      b.vy=-Math.cos(degrees)*speed;
      b.x=atX; b.y=atY;
      b.banked=true;
      b.hit=true; // neither a missed shot nor an enemy/bonus hit.
      if (!best.shard) {
        debris=[
          {x:best.x-12,y:best.y-8,r:11,vx:best.vx*0.82-43,vy:-30,a:best.a,spin:-3.2,life:3.2,shard:true},
          {x:best.x+12,y:best.y+8,r:10,vx:best.vx*0.82+43,vy:29,a:best.a+1.7,spin:2.9,life:3.2,shard:true}
        ];
        active=null;
        say(name+words.hit);
      } else {
        // Nudge the fragment so the hit reads on screen, without creating an enemy.
        best.vy+=side*15;
        say(words.shard);
      }
      ctx.sound("hit");
      return true;
    }
    function ring(o) {
      g.save();
      g.translate(o.x,o.y);
      g.rotate(o.a);
      g.beginPath();
      for (var i=0;i<verts.length;i++) {
        var a=i*2*Math.PI/verts.length, r=o.r*verts[i];
        var x=Math.cos(a)*r, y=Math.sin(a)*r;
        if (i===0) g.moveTo(x,y); else g.lineTo(x,y);
      }
      g.closePath();
      g.fillStyle=o.shard?"#C7B29A":"#A98167";
      g.fill();
      g.strokeStyle="#FFF0CE";
      g.lineWidth=o.shard?1.5:2.6;
      g.stroke();
      g.beginPath();
      g.moveTo(-o.r*0.46,-o.r*0.57);
      g.lineTo(o.r*0.16,-o.r*0.10);
      g.lineTo(-o.r*0.23,o.r*0.26);
      g.lineTo(o.r*0.4,o.r*0.60);
      g.strokeStyle="#30213B";
      g.lineWidth=2.2;
      g.stroke();
      g.restore();
    }
    function draw() {
      for (var i=0;i<debris.length;i++) ring(debris[i]);
      if (active) {
        ring(active);
        if (active.shown && active.x>0 && active.x<W) {
          g.save();
          g.font="bold 18px system-ui,sans-serif";
          g.textAlign="center"; g.textBaseline="bottom";
          var pad=Math.min(W/2, g.measureText(name).width/2+9);
          var x=Math.max(pad,Math.min(W-pad,active.x));
          g.strokeStyle="#191029"; g.lineWidth=4; g.lineJoin="round";
          g.strokeText(name,x,active.y-active.r-8);
          g.fillStyle="#FFF0CE"; g.fillText(name,x,active.y-active.r-8);
          g.restore();
        }
      }
    }
    return {start:start,update:update,strike:strike,draw:draw};
  }
  window.CEBreakerEncounter={create:create};
})();
