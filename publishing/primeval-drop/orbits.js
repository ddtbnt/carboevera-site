/* Stylized orbits and sizes, not astronomical ephemerides. */
(function (root, make) {
  "use strict";
  var api=make();
  if(typeof module==="object"&&module.exports) module.exports=api;
  else root.CEPrimevalOrbits=api;
})(typeof globalThis==="object"?globalThis:this,function(){
  "use strict";
  var TAU=2*Math.PI, AX=[58,72,86,100], PERIOD=[4.2,5.7,7.3,8.8];
  var COLORS={
    jupiter:["#e9ab86","#d18068","#f7caa2","#aa6857"],
    saturn:["#f5d9a4","#e6c998","#f3e0b8","#ceab78"],
    uranus:["#88dce1","#a6ebed","#6db9cb","#7fced5"],
    neptune:["#698fe4","#446ab3","#9ac3ff","#537acc"]
  };
  var MOONS={io:["#ffe18a","#e4a945"],europa:["#f8ecd2","#b9a57e"],ganymede:["#c5bcae","#8c8173"],callisto:["#9e968c","#716c67"],titan:["#f1b376","#b57443"],enceladus:["#e7f8ff","#8ebcd0"],rhea:["#dddbdc","#adabb1"],dione:["#e9d9c4","#9e8e82"]};
  function localId(id){return String(id||"").toLowerCase().split(/[/:_-]/).pop();}
  function sample(s,elapsed){
    if(!s||!s.planet||!Number.isFinite(s.x)||!Number.isFinite(s.y))return [];
    var dir=s.dir<0?-1:1, phase=Number.isFinite(s.phase)?s.phase:0;
    var t=Number.isFinite(elapsed)?Math.max(0,elapsed):0;
    var p=s.planet, ring=p.id==="saturn";
    var bodies=[{id:p.id,name:p.name,x:s.x,y:s.y,r:ring?36:39,planet:true,ring:ring}];
    (s.moons||[]).slice(0,4).forEach(function(m,i){
      var a=phase+i*2.39996323+dir*t*TAU/PERIOD[i], ay=AX[i]*(0.82+0.035*(i%2));
      bodies.push({id:m.id,name:m.name,x:s.x+AX[i]*Math.cos(a),y:s.y+ay*Math.sin(a),
        r:7+i,planet:false,orbitX:AX[i],orbitY:ay,behind:Math.sin(a)<0});
    });
    return bodies;
  }
  function circle(g,x,y,r){g.beginPath();g.arc(x,y,r,0,TAU);}
  function moonDot(g,m,camY){
    var x=m.x,y=m.y-camY, colors=MOONS[localId(m.id)]||["#e0d9d1","#9e9993"];
    g.fillStyle=colors[1];circle(g,x,y,m.r);g.fill();
    g.fillStyle=colors[0];circle(g,x-1.7,y-1.7,m.r*.73);g.fill();
  }
  function planetDisc(g,b,elapsed,camY){
    var x=b.x,y=b.y-camY,r=b.r, colors=COLORS[b.id]||COLORS.jupiter;
    function rings(front){
      g.save();g.translate(x,y);g.rotate(-.22);
      g.strokeStyle=front?"#f6dfb1":"#a79178";g.lineWidth=4.5;g.beginPath();
      g.ellipse(0,0,r+20,13,0,front?0:Math.PI,front?Math.PI:TAU);g.stroke();
      g.lineWidth=1.6;g.strokeStyle=front?"#dfbc83":"#947b6c";g.beginPath();
      g.ellipse(0,0,r+26,17,0,front?0:Math.PI,front?Math.PI:TAU);g.stroke();g.restore();
    }
    if(b.ring)rings(false);
    g.save();circle(g,x,y,r);g.clip();g.fillStyle=colors[0];g.fillRect(x-r,y-r,r*2,r*2);
    for(var i=0;i<7;i++){g.fillStyle=colors[1+i%3];g.fillRect(x-r,y-r+i*r*.30,r*2,r*(.13+(i%2)*.03));}
    if(b.id==="jupiter"){
      var sx=x+r*1.22*Math.sin(elapsed*.75);g.fillStyle="#b45c4a";
      g.beginPath();g.ellipse(sx,y+r*.28,r*.23,r*.092,-.09,0,TAU);g.fill();
    }
    var grad=g.createLinearGradient(x-r,y-r,x+r,y+r);grad.addColorStop(0,"rgba(255,255,255,.28)");
    grad.addColorStop(.49,"rgba(255,255,255,0)");grad.addColorStop(1,"rgba(28,19,41,.55)");
    g.fillStyle=grad;g.fillRect(x-r,y-r,r*2,r*2);g.restore();
    if(b.ring)rings(true);
  }
  function draw(g,s,elapsed,camY){
    var all=sample(s,elapsed);if(!all.length)return all;
    camY=Number.isFinite(camY)?camY:0;
    var p=all[0],moons=all.slice(1);g.save();g.lineWidth=1;g.strokeStyle="rgba(174,201,224,.35)";
    moons.forEach(function(m){g.beginPath();g.ellipse(p.x,p.y-camY,m.orbitX,m.orbitY,0,0,TAU);g.stroke();});
    moons.filter(function(m){return m.behind;}).forEach(function(m){moonDot(g,m,camY);});
    planetDisc(g,p,Number.isFinite(elapsed)?elapsed:0,camY);
    moons.filter(function(m){return !m.behind;}).forEach(function(m){moonDot(g,m,camY);});g.restore();return all;
  }
  return {sample:sample,draw:draw};
});
