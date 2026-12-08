"use strict";
const moons=Array.from(document.querySelectorAll('[data-moon]'));
const total=document.querySelector('#total');
const marks=document.querySelector('#marks');
const view=document.querySelector('#view');
const viewNote=document.querySelector('#view-note');
const light=document.querySelector('#light-toggle');
const planet=document.querySelector('#planet');
const beam=document.querySelector('#beam');
const lightStatus=document.querySelector('#light-status');
const reports=Array.from(document.querySelectorAll('[data-report]'));
const radioStatus=document.querySelector('#radio-status');
const pressed=(button)=>button.getAttribute('aria-pressed')==='true';
const setPressed=(button,value)=>button.setAttribute('aria-pressed',String(value));

function count(){
  const number=moons.filter((moon)=>!moon.hidden&&pressed(moon)).length;
  total.textContent='Đã đánh dấu: '+number;
  marks.textContent=number ? '│'.repeat(number) : 'Chưa có dấu';
}
moons.forEach((moon)=>moon.addEventListener('click',()=>{
  setPressed(moon,!pressed(moon));
  count();
}));
view.addEventListener('click',()=>{
  const second=!pressed(view);
  setPressed(view,second);
  const callisto=moons.find((moon)=>moon.dataset.moon==='Callisto');
  callisto.hidden=second;
  if(second) setPressed(callisto,false);
  viewNote.textContent=second ? 'Góc B: Callisto khuất sau Sao Mộc. Còn ba mặt trăng nhìn thấy.' : 'Góc A: cả bốn mặt trăng trong mô hình đều nhìn thấy.';
  count();
});
light.addEventListener('click',()=>{
  const blocked=!pressed(light);
  setPressed(light,blocked);
  beam.textContent=blocked ? '⊣' : '⟶';
  planet.classList.toggle('blocked',blocked);
  lightStatus.textContent=blocked ? 'Mặt Trời vẫn tự sáng. Sao Mộc trong mô hình không nhận được ánh sáng để phản xạ.' : 'Ánh sáng từ Mặt Trời chiếu tới Sao Mộc; phần chiếu sáng phản xạ ánh sáng.';
});
const replies={
  number:'Byte: “Ba gì nhỉ? Tớ cần biết cậu đã đếm vật gì và ở góc nào.”',
  claim:'Byte: “Cậu thấy ba, nhưng Callisto chỉ đang khuất. Đừng biến điều chưa thấy thành điều không có.”',
  observation:'Byte: “Hiểu rồi. Cậu nói rõ góc nhìn, vật được đếm và số đã thấy. Tớ có thể thử quan sát lại!”'
};
reports.forEach((button)=>button.addEventListener('click',()=>{
  reports.forEach((choice)=>setPressed(choice,choice===button));
  radioStatus.textContent=replies[button.dataset.report];
}));
