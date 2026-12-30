/* HungMed UI next — opt-in only (?ui=next). Classic remains default. */
(function(){
'use strict';
var params=new URLSearchParams(location.search);
var ui=params.get('ui');
window.HM_UI_NEXT=(ui==='next');
function withUi(url,next){var u=new URL(url,location.href);u.searchParams.set('ui',next?'next':'classic');return u.pathname.split('/').pop()+u.search+u.hash;}
window.HM_UI={next:window.HM_UI_NEXT,classicUrl:function(){return withUi(location.href,false);},nextUrl:function(){return withUi(location.href,true);}};
function addToggle(){
 var a=document.createElement('a');a.id='hmUiToggle';a.href=window.HM_UI_NEXT?window.HM_UI.classicUrl():window.HM_UI.nextUrl();
 a.textContent=window.HM_UI_NEXT?'Về giao diện cũ':'Giao diện mới';
 a.style.cssText='position:fixed;right:12px;bottom:76px;z-index:90;padding:8px 11px;border-radius:8px;background:var(--surface,#1b1f23);color:var(--accent,#90daf0);border:1px solid var(--border,#30363d);font:600 12px system-ui;text-decoration:none';
 document.body.appendChild(a);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',addToggle);else addToggle();
if(!window.HM_UI_NEXT)return;

var SPECS=['san','ped','ngoai','chanthuong','ogs','art','fus','obgyn','giaiphau','sinhly','hoasinh','faq'];
var LIBRARY=[['Lâm sàng',['san','ped','ngoai','chanthuong']],['Chuyên sâu Sản',['ogs','art','fus']],['Nền tảng, sách & hỏi đáp',['obgyn','giaiphau','sinhly','hoasinh','faq']]];
var esc=function(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});};
window.HM_norm=function(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/\s+/g,' ').trim();};
window.HM_rank=function(l,q){q=window.HM_norm(q);if(!q)return 0;var id=window.HM_norm(l.id),t=window.HM_norm(l.title),c=window.HM_norm((l.chapter||'')+' '+(l.block||''));
 if(id===q)return 100;if(id.indexOf(q)===0)return 90;if(t===q)return 80;if(t.indexOf(q)>=0)return 70;
 var words=q.split(' ');if(words.every(function(w){return t.indexOf(w)>=0;}))return 60;
 if(words.every(function(w){return (id+' '+t+' '+c).indexOf(w)>=0;}))return 40;return 0;};
/* Pilot metadata SAN/OGS: one primary group + secondary tags, derived from real chapter/id/title. */
var SAN_GROUPS=[['cap-cuu','Cấp cứu Sản Phụ khoa','Đi thẳng theo vấn đề cần tra'],['phong-sinh','Phòng sinh & chuyển dạ','Khởi phát, theo dõi và ra quyết định'],['kham-thai','Khám thai & bệnh lý thai kỳ','Theo dõi trước sinh'],['hau-san','Hậu sản','Theo dõi mẹ và hẹn khám lại'],['phu-khoa','Phụ khoa','Nội tiết, triệu chứng và chuyển tuyến'],['ky-thuat','Kỹ năng & thực hành','Thực hành có giám sát']];
var OGS_GROUPS=[['muc-luc','Mục lục','Sinh từ dữ liệu thật'],['an-toan','Trước mổ, phẫu trường & an toàn','Quan sát có giám sát'],['ca-san','Ca mổ sản khoa','Quan sát có giám sát'],['ca-phu','Thủ thuật & phẫu thuật phụ khoa','Quan sát có giám sát'],['hau-phau','Hậu phẫu & ca phức tạp','Quan sát có giám sát']];
function sanGroup(l){var id=l.id,t=window.HM_norm(l.title),ch=l.chapter||'';
 if(id.indexOf('OB-CC-')===0)return'cap-cuu';
 if(ch.indexOf('Kỹ thuật')>=0||id.indexOf('KN-SK-')===0)return'ky-thuat';
 if(/chuyen da|do de|de chi huy|khoi phat|thai qua ngay|ngoi bat thuong|vbac|oi vo|de non|ho eo/.test(t))return'phong-sinh';
 if(/hau san|bang huyet|nhiem trung hau/.test(t))return'hau-san';
 if(/thai ky|thai som|thai chet|da thai|kham thai|tien thai|thai ky|rau|thai ngoai|mat thai|giam sat thai|tien san giat|dai thao duong|thieu mau|benh tim|benh than|non nghen|nhiem trung tieu|nhiem trung chu sinh|huyet khoi|ra huyet nua sau/.test(t))return'kham-thai';
 if(ch.indexOf('Phụ khoa')>=0||ch.indexOf('Nội tiết')>=0||ch.indexOf('Siêu âm Phụ')>=0||/phu khoa|khi hu|vo kinh|buong trung|man kinh|ung thu|khoi phan phu|viem vung chau|sa tang|tieu khong|hiem muon|thai trung|asherman|dinh buong/.test(t))return'phu-khoa';
 return'kham-thai';}
function ogsGroup(l){var n=parseInt((l.id.match(/(\d+)$/)||[])[1]||'0',10);
 if(l.id==='OGS-00')return'muc-luc';
 if([1,2,5,10,11,12,13,14].indexOf(n)>=0)return'an-toan';
 if([3,6].indexOf(n)>=0)return'ca-san';
 if([8,19].indexOf(n)>=0)return'hau-phau';
 return'ca-phu';}
window.HM_groupOf=function(spec,l){return spec==='ogs'?ogsGroup(l):sanGroup(l);};
window.HM_tagsOf=function(spec,l){var tags=[];var t=window.HM_norm(l.title);
 if(/cap cuu|soc|bang huyet|san giat/.test(t))tags.push('cấp cứu');
 if(/chuyen da|phong sinh|do de/.test(t))tags.push('phòng sinh');
 if(spec==='ogs')tags.push('quan sát có giám sát');return tags;};

var css=document.createElement('style');css.textContent=
'.hm-lib{max-width:1224px;margin:auto;color:var(--text)}'+
'.hm-lib h1{font-size:clamp(32px,4vw,50px);line-height:1.09;letter-spacing:-.045em;margin:7px 0 8px}'+
'.hm-eyebrow{font:650 11px ui-monospace,monospace;letter-spacing:.075em;text-transform:uppercase;color:var(--accent)}'+
'.hm-search{position:relative;margin-top:22px}.hm-search input{width:100%;height:52px;border:1px solid var(--border);background:var(--surface);color:var(--text);border-radius:9px;padding:0 14px;font-size:16px}'+
'.hm-results{position:absolute;left:0;right:0;top:calc(100% + 7px);background:var(--surface);border:1px solid var(--border);border-radius:9px;overflow:auto;max-height:60vh;z-index:60;box-shadow:0 10px 24px #0008}'+
'.hm-row{display:grid;grid-template-columns:90px minmax(0,1fr);gap:10px;padding:11px 13px;color:var(--text);text-decoration:none;border-top:1px solid var(--border)}'+
'.hm-row:first-child{border-top:0}.hm-row:hover,.hm-row:focus-visible{background:var(--surface-2);outline:2px solid var(--accent);outline-offset:-2px}'+
'.hm-code{font:650 11px ui-monospace,monospace;color:var(--accent)}.hm-sub{color:var(--text-muted);font-size:12px}'+
'.hm-quick{display:flex;flex-wrap:wrap;gap:8px;margin-top:13px}.hm-chip{padding:7px 10px;border:1px solid var(--border);border-radius:6px;background:var(--surface);color:var(--text);text-decoration:none;font-size:12px;font-weight:600}'+
'.hm-chip.warm{color:#ffd198;background:#302820}.hm-split{display:grid;grid-template-columns:1.12fr 1fr;gap:20px;margin-top:26px}'+
'.hm-resume{display:block;padding:16px;border-radius:8px;background:var(--surface-2);color:var(--text);text-decoration:none;border:1px solid var(--accent)}'+
'.hm-pinned{border:1px solid var(--border);border-radius:8px;overflow:hidden}.hm-pinrow{display:flex;justify-content:space-between;align-items:center;padding:10px 12px;border-top:1px solid var(--border)}'+
'.hm-pinrow:first-child{border-top:0}.hm-pinrow a{color:var(--text);text-decoration:none;font-weight:600}'+
'.hm-libcols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:13px}'+
'.hm-book{display:flex;align-items:center;gap:9px;min-height:44px;border-bottom:1px solid var(--border);color:var(--text);text-decoration:none;font-size:13px}'+
'.hm-book strong{flex:1}.hm-count{font:11px ui-monospace,monospace;color:var(--text-muted)}'+
'.hm-group{border:1px solid var(--border);border-radius:8px;margin-top:8px;background:var(--surface)}'+
'.hm-group summary{cursor:pointer;padding:13px;min-height:52px}.hm-group summary strong{display:block}.hm-group .hm-row{margin:0 12px}'+
'button.hm-pin{background:none;border:0;color:var(--accent);cursor:pointer;padding:8px}'+
'@media(max-width:700px){.hm-split,.hm-libcols{grid-template-columns:1fr}.hm-lib h1{font-size:33px}.hm-row{grid-template-columns:72px minmax(0,1fr)}}';
document.head.appendChild(css);

function pins(){try{var p=JSON.parse(localStorage.getItem('hungmed_ui_next_pins')||'[]');return Array.isArray(p)?p.filter(function(x){return SPECS.indexOf(x)>=0;}):[];}catch(e){return[];}}
window.HM_togglePin=function(spec){var p=pins(),i=p.indexOf(spec);if(i>=0)p.splice(i,1);else p.push(spec);
 try{localStorage.setItem('hungmed_ui_next_pins',JSON.stringify(p));}catch(e){}
 if(window.HM_rerenderHome)window.HM_rerenderHome();};
function lessonHref(spec,id){return '?k='+encodeURIComponent(spec)+'&bai='+encodeURIComponent(id)+'&ui=next';}
function searchHtml(){return '<section class="hm-search" aria-label="Tra cứu"><input id="hmSearch" type="search" placeholder="Tìm bài, mã bài hoặc từ khóa…" aria-label="Tìm bài, mã bài hoặc từ khóa" autocomplete="off"><div id="hmResults" class="hm-results" hidden></div></section>';}
function bindSearch(ctx){
 var input=document.getElementById('hmSearch');if(!input)return;
 input.addEventListener('input',function(){
  var q=input.value.trim(),panel=document.getElementById('hmResults');
  if(!q){panel.hidden=true;panel.innerHTML='';return;}
  panel.hidden=false;panel.innerHTML='<div class="hm-row"><span></span><span>Đang tra toàn thư viện…</span></div>';
  var D=window.HUNG_MED_DATA;
  var done=function(){
   if(input.value.trim()!==q)return;
   var data=ctx.getData(),rows=[];
   SPECS.forEach(function(spec){(data[spec]||[]).forEach(function(l){var s=window.HM_rank(l,q);if(s)rows.push({spec:spec,l:l,s:s});});});
   rows.sort(function(a,b){return b.s-a.s||a.l.id.localeCompare(b.l.id,'vi',{numeric:true});});
   rows=rows.slice(0,30);
   panel.innerHTML='<div style="padding:9px 13px" class="hm-sub">'+rows.length+' kết quả</div>'+(rows.length?rows.map(function(r){
     return '<a class="hm-row" href="'+lessonHref(r.spec,r.l.id)+'"><span class="hm-code">'+esc(r.l.id)+'</span><span><strong>'+esc(r.l.title)+'</strong><br><small class="hm-sub">'+esc((ctx.meta[r.spec]||{}).name||r.spec)+'</small></span></a>';}).join(''):'<p style="padding:14px">Không có bài khớp.</p>');
  };
  if(D&&D.loadAll)D.loadAll().then(done).catch(done);else done();
 });
 input.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){var f=document.querySelector('#hmResults a');if(f){e.preventDefault();f.focus();}}});
}
window.HM_renderHome=function(container,ctx){
 var data=ctx.getData(),total=(data.metadata&&data.metadata.total_all)||SPECS.reduce(function(a,s){return a+ctx.count(s);},0);
 var bm=(typeof bmLoad==='function')?bmLoad():[];
 var resume=bm.length?'<section><h2>Tiếp tục học</h2><a class="hm-resume" href="'+lessonHref(bm[0].spec,bm[0].id)+'"><span class="hm-code">'+esc(bm[0].id)+'</span><strong style="display:block;margin:4px 0">'+esc(bm[0].title)+'</strong><span class="hm-sub">Đọc tiếp từ '+esc(bm[0].pct)+'% · '+esc(bm[0].specName||bm[0].spec)+'</span></a></section>':'';
 var p=pins();
 var pinned='<section><h2>Đã ghim</h2><div class="hm-pinned">'+(p.length?p.map(function(s){
   return '<div class="hm-pinrow"><a href="?k='+s+'&ui=next">'+esc(ctx.meta[s].name)+'</a><button class="hm-pin" aria-pressed="true" aria-label="Bỏ ghim '+esc(ctx.meta[s].name)+'" onclick="HM_togglePin(\''+s+'\')">📌</button></div>';}).join('')
   :'<p style="padding:14px" class="hm-sub">Chưa ghim bộ nào. Mở một bộ và bấm ghim.</p>')+'</div></section>';
 var cols=LIBRARY.map(function(col){return '<section><h3 class="hm-eyebrow">'+col[0]+'</h3>'+col[1].map(function(s){
   return '<a class="hm-book" href="?k='+s+'&ui=next"><span>'+esc(ctx.meta[s].icon||'')+'</span><strong>'+esc(ctx.meta[s].name)+'</strong><span class="hm-count">'+ctx.count(s)+'</span><span>›</span></a>';}).join('')+'</section>';}).join('');
 container.innerHTML='<div class="hm-lib"><div class="hm-eyebrow">Sổ tay lâm sàng / Thư viện học tập · '+total+' bài</div><h1>Tra cứu &amp; học tiếp</h1><p class="hm-sub">Tìm đúng bài cần đọc, rồi quay lại lộ trình khi có thời gian.</p>'
  +searchHtml()
  +'<div class="hm-quick"><a class="hm-chip warm" href="?k=san&ui=next#cap-cuu">⚠ Cấp cứu Sản</a><a class="hm-chip" href="?k=san&ui=next#phong-sinh">Phòng sinh</a><a class="hm-chip" href="?k=ogs&ui=next">Phòng mổ OGS</a></div>'
  +'<div class="hm-split">'+resume+pinned+'</div>'
  +'<section style="margin-top:29px;border-top:1px solid var(--border);padding-top:20px"><h2>Thư viện</h2><div class="hm-libcols">'+cols+'</div></section></div>';
 bindSearch(ctx);
};
window.HM_renderCatalog=function(container,ctx,spec,openGroup){
 var pool=ctx.getData()[spec]||[],groups=spec==='ogs'?OGS_GROUPS:SAN_GROUPS,meta=ctx.meta[spec],p=pins();
 var by={};pool.forEach(function(l){var g=window.HM_groupOf(spec,l);(by[g]=by[g]||[]).push(l);});
 var assigned=Object.keys(by).reduce(function(a,k){return a+by[k].length;},0);
 var html='<div class="hm-lib"><div class="hm-eyebrow">'+(spec==='ogs'?'Kỹ thuật phẫu thuật / Quan sát có giám sát':'Lâm sàng / Khối Sản')+'</div><h1>'+esc(meta.name)+'</h1><p class="hm-sub">'+esc(meta.desc)+' · '+pool.length+' bài · đã phân nhóm '+assigned+'/'+pool.length+'</p>'
  +'<button class="hm-chip" aria-pressed="'+(p.indexOf(spec)>=0)+'" onclick="HM_togglePin(\''+spec+'\')">'+(p.indexOf(spec)>=0?'Bỏ ghim bộ học':'Ghim bộ học')+'</button>'
  +searchHtml()
  +'<div class="hm-quick">'+groups.slice(0,3).map(function(g){return '<a class="hm-chip'+(g[0]==='cap-cuu'?' warm':'')+'" href="?k='+spec+'&ui=next#'+g[0]+'">'+esc(g[1])+'</a>';}).join('')+'</div>'
  +'<h2 style="margin-top:26px">'+(spec==='ogs'?'Mục lục OGS':'Danh mục theo tình huống')+'</h2>';
 if(spec==='ogs')html+='<p class="hm-sub">'+Math.max(0,pool.length-1)+' bài học · 1 mục lục (OGS-00)</p>';
 html+=groups.map(function(g){var items=by[g[0]]||[];if(!items.length)return'';
   return '<details class="hm-group" id="group-'+g[0]+'"'+(openGroup===g[0]?' open':'')+'><summary><strong>'+esc(g[1])+'</strong><small class="hm-sub">'+items.length+' bài · '+esc(g[2])+'</small></summary>'
    +items.map(function(l){return '<a class="hm-row" href="'+lessonHref(spec,l.id)+'"><span class="hm-code">'+esc(l.id)+'</span><span><strong>'+esc(l.title)+'</strong>'+(window.HM_tagsOf(spec,l).length?'<br><small class="hm-sub">'+esc(window.HM_tagsOf(spec,l).join(' · '))+'</small>':'')+'</span></a>';}).join('')+'</details>';}).join('');
 html+='</div>';container.innerHTML=html;bindSearch(ctx);
 if(openGroup){var el=document.getElementById('group-'+openGroup);if(el)el.scrollIntoView({block:'nearest'});}
};
/* OGS-00 generated index from real data, 19 links, no self-link. */
window.HM_injectOgs00=function(ctx){
 var pool=(ctx.getData().ogs||[]).filter(function(l){return l.id!=='OGS-00';});
 var body=document.getElementById('singleArticleBody')||document.getElementById('mobileArticleBody');
 if(!body||document.getElementById('hmOgs00Index'))return;
 var nav=document.createElement('nav');nav.id='hmOgs00Index';nav.setAttribute('aria-label','Mục lục OGS sinh từ dữ liệu');
 nav.innerHTML='<h2>Mục lục OGS ('+pool.length+' bài)</h2>'+pool.map(function(l){
   return '<a class="hm-row" href="'+lessonHref('ogs',l.id)+'"><span class="hm-code">'+esc(l.id)+'</span><span>'+esc(l.title)+'<br><small class="hm-sub">Quan sát có giám sát</small></span></a>';}).join('');
 body.insertBefore(nav,body.firstChild);
};
})();
