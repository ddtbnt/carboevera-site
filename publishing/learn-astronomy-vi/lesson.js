"use strict";
const moons=Array.from(document.querySelectorAll('[data-moon]'));
const total=document.querySelector('#total');
const marks=document.querySelector('#marks');
const moonFact=document.querySelector('#moon-fact');
const moonRecords=new Map();
let activeMoon=null;
function showMoonFact() {
  const record=activeMoon && moonRecords.get(activeMoon.dataset.moon);
  const visible=record && !activeMoon.hidden && pressed(activeMoon);
  moonFact.hidden=!visible;
  moonFact.textContent=visible ? record.name.vi+': '+record.fact.vi : '';
}
async function loadMoonRecords() {
  try {
    const response=await fetch('/adventure/astronomy-catalog.v1.json');
    if(!response.ok) return;
    const catalog=await response.json();
    if(catalog?.schemaVersion!==1 || !catalog.records) return;
    for(const moon of moons) {
      const record=catalog.records[moon.dataset.moon];
      if(record?.parentId==='jupiter' && record.type==='moon' &&
         typeof record.name?.vi==='string' && record.name.vi.trim() &&
         typeof record.fact?.vi==='string' && record.fact.vi.trim()) {
        moonRecords.set(moon.dataset.moon,record);
      }
    }
    showMoonFact();
  } catch (_) {
    // The astronomy lesson remains independent of catalog availability.
  }
}
const view=document.querySelector('#view');
const viewNote=document.querySelector('#view-note');
const light=document.querySelector('#light-toggle');
const predictions=Array.from(document.querySelectorAll('[data-prediction]'));
const predictionStatus=document.querySelector('#prediction-status');
let prediction=null;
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
  activeMoon=pressed(moon) ? moon : null;
  count();
  showMoonFact();
}));
view.addEventListener('click',()=>{
  const second=!pressed(view);
  setPressed(view,second);
  const callisto=moons.find((moon)=>moon.dataset.moon==='jupiter-callisto');
  callisto.hidden=second;
  if(second) setPressed(callisto,false);
  viewNote.textContent=second ? 'Góc B: Callisto khuất sau Sao Mộc. Còn ba mặt trăng nhìn thấy.' : 'Góc A: cả bốn mặt trăng trong mô hình đều nhìn thấy.';
  count();
  showMoonFact();
});
predictions.forEach((button)=>button.addEventListener('click',()=>{
  prediction=button.dataset.prediction;
  predictions.forEach((choice)=>setPressed(choice,choice===button));
  setPressed(light,false);
  beam.textContent='⟶';
  planet.classList.remove('blocked');
  predictionStatus.textContent='Dự đoán đã ghi: '+button.textContent.trim()+'.';
  lightStatus.textContent='Tấm chắn đang mở. Bấm nút để thử dự đoán.';
  light.disabled=false;
}));
light.addEventListener('click',()=>{
  if(!prediction) return;
  const blocked=!pressed(light);
  setPressed(light,blocked);
  beam.textContent=blocked ? '⊣' : '⟶';
  planet.classList.toggle('blocked',blocked);
  lightStatus.textContent=blocked
    ? (prediction==='jupiter' ? 'Đúng như em dự đoán! ' : 'Kết quả khác với dự đoán này. ')
      +'Mặt Trời vẫn tự phát ánh sáng. Sao Mộc trong mô hình tối đi vì không còn ánh sáng Mặt Trời để phản chiếu.'
    : 'Tấm chắn lại mở. Ánh sáng từ Mặt Trời chiếu tới Sao Mộc.';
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

loadMoonRecords();
