/* Shared shell for standalone static articles. Load before reader initialization. */
const locale = document.documentElement.lang;
const supported = ['en','vi','fr'];
const lang = supported.includes(locale) ? locale : 'en';
const labels = {en:['Home','Library','Encyclopedia','Observatory','Feedback'],vi:['Trang chủ','Thư viện','Bách khoa tri thức','Tản mạn','Góp ý'],fr:['Accueil','Bibliothèque','Encyclopédie','Observatoire','Avis']}[lang];
const routes = ['', 'read/', 'wiki/', 'observatory/', 'feedback/'];
function navigation(){
  const nav=document.createElement('nav');
  nav.setAttribute('aria-label',labels[0]);
  routes.forEach((route,i)=>{
    const a=document.createElement('a');
    a.href='/'+lang+'/'+route;
    a.textContent=labels[i];
    nav.append(a);
  });
  return nav;
}
class CEHeader extends HTMLElement {
  connectedCallback(){
    if(this.dataset.ready)return;
    const header=document.createElement('header');
    header.className='site';
    const wrap=document.createElement('div');
    wrap.className='wrap nav';
    const logo=document.createElement('a');
    logo.className='logo';logo.href='/'+lang+'/';logo.textContent='CarboEvera';
    wrap.append(logo,navigation());header.append(wrap);
    this.replaceChildren(header);this.dataset.ready='true';
  }
}
class CEFooter extends HTMLElement {
  connectedCallback(){
    if(this.dataset.ready)return;
    const footer=document.createElement('footer');footer.className='site';
    const wrap=document.createElement('div');wrap.className='wrap foot';
    const brand=document.createElement('strong');brand.textContent='CarboEvera · The Child of Stars';
    wrap.append(brand,navigation());footer.append(wrap);
    this.replaceChildren(footer);this.dataset.ready='true';
  }
}
customElements.define('ce-header',CEHeader);
customElements.define('ce-footer',CEFooter);
