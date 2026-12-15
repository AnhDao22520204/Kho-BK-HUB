/* RFID chung: 1 rổ = 1 thẻ, trong rổ có nhiều món quản lý theo số lượng.
   Phần này hệ thống CHƯA CÓ, là thiết kế đề xuất. Dùng chung cho bk-hub.html và 2 màn điện thoại.
   Dữ liệu nằm ở localStorage "sfRo" (nút Đặt lại dữ liệu ở mục lục sẽ xoá). */
(()=>{
const KHOA='sfRo2',TT=['Nguyên seal','Đã dùng'];
const SP=[['SP-0301','Son dưỡng Dove (hàng mẫu)','Dove'],['SP-0302','Mi giả tự nhiên (hàng mẫu)','Mây Atelier'],['SP-0303','Bút chì kẻ mày (hàng mẫu)','Clio'],['SP-0304','Dây buộc tóc (hàng mẫu)','An Nhiên Home']];
const KV=['Tòa chính · Tầng G · Kho Lucky','Tòa chính · Tầng G · Kho Min','Tòa chính · Tầng G · Kho Mit'];
const STU=['Stu 1','Stu 2','Stu 3'];
const LOAI={studio:['Xuất studio','XS','studio-checkouts'],muon:['Khoản mượn','KM','loans'],vc:['Vận chuyển','PX','shipments']};
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const t=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const chu=e=>(e?.textContent||'').trim().replace(/\s+/g,' ');
const bo=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d');
const so=n=>String(n).padStart(2,'0');
const gio=()=>{const d=new Date();return`${so(d.getHours())}:${so(d.getMinutes())} ${d.getDate()} thg ${d.getMonth()+1}`};
const homnay=()=>{const d=new Date();return`${so(d.getDate())}/${so(d.getMonth()+1)}/${d.getFullYear()}`};
const thuTu=x=>x.hsd?+x.hsd.split('/').reverse().join(''):99999999;
const WEB=typeof VAI!=='undefined';
const toi=()=>WEB?({admin:'Admin','quan-kho':'Quản kho A','pic-chinh':'LUCKY'}[vai]||'PIC phụ A'):'PIC phụ A';
const goc=()=>WEB?VAI[vai]:'/staff';
const di2=u=>{if(WEB)di(goc()+u);else location.href='bk-hub.html#/pic-phu/staff'+u};
const dsDonVi=()=>WEB&&vai==='admin'?'/tags':WEB&&vai==='quan-kho'?'/units':'/mine/units';
const dsPhieu=l=>(WEB&&(vai==='admin'||vai==='quan-kho')?'/':'/mine/')+LOAI[l][2];
const tao=l=>{const c=[LOAI[l][2],...(l==='muon'?['requests']:[])].map(x=>'/'+x+'/new');return WEB?c.find(x=>R.trang[goc()+x]):c[0]};
const nhan=m=>{if(WEB)bao(m);else if(window.fToast)fToast(t(m))};

/* ---------- dữ liệu ---------- */
let S;
const luu=()=>{try{localStorage.setItem(KHOA,JSON.stringify(S))}catch(e){}};
const them=(ds,p)=>{if(p.q<1)return;const c=ds.find(x=>['it','d','hsd','tt','noi'].every(k=>(x[k]||'')===(p[k]||'')));c?c.q+=p.q:ds.push({...p})};
// lấy q món khớp điều kiện, đợt hết hạn sớm nhất ra trước; trả về các phần đã lấy
const lay=(ds,dk,q)=>{const ra=[];for(const x of ds.filter(dk).sort((a,b)=>thuTu(a)-thuTu(b))){if(q<1)break;const n=Math.min(q,x.q);x.q-=n;q-=n;ra.push({...x,q:n})}for(let i=ds.length;i--;)if(ds[i].q<1)ds.splice(i,1);return ra};
const tong=(ds,dk=()=>1)=>ds.filter(dk).reduce((a,x)=>a+x.q,0);
const ma=(sp,n)=>{const d=S.ma[sp]??=[];let i=d.findIndex(x=>bo(x)===bo(n));if(i<0)i=d.push(n)-1;return sp+'-'+so(i+1)};
const roi=id=>S.ro.find(r=>r.id===id||r.epc===id);
const phieuCua=r=>S.px.filter(p=>p.ro===r.id);
const ngoai=(r,it)=>phieuCua(r).flatMap(p=>p.con).filter(x=>!it||x.it===it);
const mon=r=>{const m={};[...r.kho,...ngoai(r)].forEach(x=>m[x.it]=1);Object.keys(r.ten2).forEach(k=>m[k]=1);return Object.keys(m).sort()};
const gomNoi=ds=>{const o={};ds.forEach(x=>o[x.noi]=(o[x.noi]||0)+x.q);return Object.entries(o).map(([k,v])=>`${k}: ${v}`).join(' · ')};
const ghi=(o,v,x)=>o.ls.unshift({t:gio(),m:Date.now(),ai:toi(),v,...(x?{...x,ct:x.ct.map(({it,tt,q})=>({it,tt,q})),sau:tong(o.kho)}:{})});
const KHO='Kho Lucky',NGOAI='Ngoài kho';
// tất cả dòng có chi tiết món, mới nhất trước; dau: + vào kho, − ra kho, 0 không đổi tồn
const nhatKy=()=>S.ro.flatMap(r=>r.ls.filter(x=>x.ct).map(x=>({r,x,n:tong(x.ct),dau:x.den===KHO?1:x.tu===KHO?-1:0}))).sort((a,b)=>b.x.m-a.x.m);
const tenMon=(r,it)=>r.ten2[it].n,tenSP=c=>(SP.find(x=>x[0]===c)||['','',''])[1],hieu=c=>(SP.find(x=>x[0]===c)||['','',''])[2];

function moiRo(f){const r={id:'RFID-'+String(S.ro.length+1).padStart(3,'0'),epc:f.epc,ten:f.ten,kv:f.kv,kho:[],ten2:{},ls:[],mat:0,huy:0,vao:0,ra:0,ve:0};S.ro.push(r);return r}
function nhapRo(r,f){let n=0;const ct=[];f.sp.forEach(s=>s.pl.forEach(x=>{const it=ma(s.sp,x.n);r.ten2[it]={n:x.n,sp:s.sp};them(r.kho,{it,d:f.ngay,hsd:x.hsd,tt:x.tt,q:x.q});ct.push({it,tt:x.tt,q:x.q});n+=x.q}));r.vao+=n;
 ghi(r,`Nhập kho ${n} món (đợt ${f.ngay}): `+f.sp.flatMap(s=>s.pl.map(x=>`${x.q} ${x.n} ${x.tt.toLowerCase()}`)).join(', '),{nv:'Nhập mới',tu:NGOAI,den:KHO,ct});return n}
function taoPhieu(l,r,dong,o){const p={id:LOAI[l][1]+'-'+(401+S.px.length),l,ro:r.id,noi:o.noi,han:o.han||'',gc:o.gc||'',t:gio(),ai:toi(),yc:dong,con:[],xuat:{},tra:{},ls:[],cho:l==='muon'};
 S.px.unshift(p);ghi(p,l==='muon'?`Tạo yêu cầu mượn cho ${o.noi}`:`Tạo phiếu, nơi nhận ${o.noi}`);if(!p.cho)giao(p);return p}
function giao(p){const r=roi(p.ro);p.cho=false;const ten=[];p.yc.forEach(y=>{lay(r.kho,x=>x.it===y.it&&x.tt===y.tt,y.q).forEach(x=>{them(p.con,{...x,noi:p.noi});p.xuat[y.it]=(p.xuat[y.it]||0)+x.q});ten.push(`${y.q} ${tenMon(r,y.it)} ${y.tt.toLowerCase()}`)});
 const n=tong(p.yc);r.ra+=n;ghi(r,`${LOAI[p.l][0]} ${p.id}: ${ten.join(', ')} → ${p.noi}`,{nv:LOAI[p.l][0],tu:KHO,den:p.noi,ct:p.yc});ghi(p,`Đã giao ${n} món, thẻ RFID vẫn ở rổ`)}
function chuyen(p,it,tu,tt,q,den,tt2,gc){const r=roi(p.ro);lay(p.con,x=>x.it===it&&x.noi===tu&&x.tt===tt,q).forEach(x=>them(p.con,{...x,noi:den,tt:tt2}));
 const v=`Chuyển ${q} ${tenMon(r,it)} từ ${tu} sang ${den}`+(tt2!==tt?`, đổi sang ${tt2.toLowerCase()}`:'')+(gc?` · ${gc}`:'');ghi(p,v);ghi(r,`${p.id}: ${v}`,{nv:'Chuyển studio',tu,den,ct:[{it,tt:tt2,q}]})}
function nhanVe(p,ds,gc){const r=roi(p.ro),ct=[],tuDau=new Set();let n=0;const ten=[];ds.forEach(({it,noi,a,b})=>{
  const vao=(l,tt)=>l.forEach(x=>{const{noi:_,...y}=x;them(r.kho,{...y,tt});p.tra[it]=(p.tra[it]||0)+x.q;n+=x.q});
  // hàng đã dùng lấy từ phần đã dùng trước, còn thiếu thì lấy từ phần nguyên seal (vừa bị mở ở ngoài)
  vao(lay(p.con,x=>x.it===it&&x.noi===noi&&x.tt===TT[0],a),TT[0]);
  const c=Math.min(b,tong(p.con,x=>x.it===it&&x.noi===noi&&x.tt===TT[1]));vao(lay(p.con,x=>x.it===it&&x.noi===noi&&x.tt===TT[1],c),TT[1]);vao(lay(p.con,x=>x.it===it&&x.noi===noi,b-c),TT[1]);
  if(a)ten.push(`${a} ${tenMon(r,it)} nguyên seal`);if(b)ten.push(`${b} ${tenMon(r,it)} đã dùng`);tuDau.add(noi);if(a)ct.push({it,tt:TT[0],q:a});if(b)ct.push({it,tt:TT[1],q:b})});
 r.ve+=n;const v=`Nhập lại kho ${n} món: ${ten.join(', ')}`+(gc?` · ${gc}`:'');ghi(p,v);ghi(r,`${p.id}: ${v}`,{nv:'Nhập lại kho',tu:[...tuDau].join(', '),den:KHO,ct});return n}

/* cảnh dựng sẵn theo ví dụ rổ son: nhap → xuat → chuyen → tra */
function canh(c){S={ma:{},ro:[],px:[]};const f={epc:'E2003412000000000000B001',ten:'Rổ son',kv:KV[0],ngay:homnay(),sp:[{sp:'SP-0301',pl:[['Son hồng',5],['Son đỏ',3],['Son cam',2]].map(([n,q])=>({n,q,tt:TT[0],hsd:'31/12/2027'}))}]};
 const r=moiRo(f);nhapRo(r,f);const b=['nhap','xuat','chuyen','tra'].indexOf(c);
 if(b>0){const p=taoPhieu('studio',r,[{it:'SP-0301-02',tt:TT[0],q:2}],{noi:'Stu 2',gc:'Phục vụ Live'});
  if(b>1)chuyen(p,'SP-0301-02','Stu 2',TT[0],1,'Stu 3',TT[0],'');
  if(b>2)nhanVe(p,[{it:'SP-0301-02',noi:'Stu 2',a:1,b:0},{it:'SP-0301-02',noi:'Stu 3',a:0,b:1}],'')}
 luu()}
try{S=JSON.parse(localStorage.getItem(KHOA))}catch(e){}
if(!S||!S.ro)canh('nhap');

/* ---------- mảnh giao diện ---------- */
const nut=(v,ten,k='',o='')=>/^moxuat/.test(v)&&!tao(v.split('|')[1])?'':`<button type="button" class="ro-b ${k}" data-ro="${t(v)}" ${o}>${ten}</button>`;
const huy=(x,k='')=>`<span class="ro-h ${k}">${t(x)}</span>`;
const chon=(id,ds,v,ph)=>`<select class="ro-i" data-ri="${id}">${ph?`<option value="">${ph}</option>`:''}${ds.map(d=>{const[a,b]=Array.isArray(d)?d:[d,d];return`<option value="${t(a)}"${a===v?' selected':''}>${t(b)}</option>`}).join('')}</select>`;
const o1=(id,v,ph='',x='')=>`<input class="ro-i" data-ri="${id}" value="${t(v)}" placeholder="${t(ph)}" ${x}>`;
const f1=(ten,h,bb)=>`<label class="ro-f"><span>${ten}${bb?' <i>*</i>':''}</span>${h}</label>`;
let Q={},sauDem=()=>{};
const dem=(k,max,v=0)=>{Q[k]=Math.min(Q[k]??v,max);return`<span class="ro-st"><button type="button" data-ro="buoc|${t(k)}|-1" aria-label="Bớt 1">−</button><input type="number" min="0" max="${max}" data-rq="${t(k)}" value="${Q[k]}" aria-label="Số lượng"><button type="button" data-ro="buoc|${t(k)}|1" aria-label="Thêm 1">+</button></span>`};
const SONG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="1.6"/><path d="M8.5 8.5a5 5 0 0 0 0 7M15.5 8.5a5 5 0 0 1 0 7M5.6 5.6a9 9 0 0 0 0 12.8M18.4 5.6a9 9 0 0 1 0 12.8"/></svg>';
const RO_SVG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9h18l-2 10a1.5 1.5 0 0 1-1.5 1.2h-11A1.5 1.5 0 0 1 5 19zM8 9l3-5.5M16 9l-3-5.5M9 13v3.5M15 13v3.5"/></svg>';
const vun=(a,b)=>`<div class="ro-vun"><button type="button" data-ro="di|${a[0]}" aria-label="Quay lại">‹</button><a data-ro="di|${a[0]}">${a[1]}</a><em>›</em><b>${t(b)}</b></div>`;
const bangCt=(r,x,gon)=>gon?x.ct.map(c=>`${t(tenMon(r,c.it))} · ${c.tt} × ${c.q}`).join('<br>'):`<table class="ro-t ro-ct"><thead><tr><th>Mã món con</th><th>Phân loại</th><th>Tình trạng</th><th class="n">Số lượng</th></tr></thead><tbody>${x.ct.map(c=>`<tr><td>${c.it}</td><td><b>${t(tenMon(r,c.it))}</b></td><td>${c.tt}</td><td class="n">${c.q}</td></tr>`).join('')}</tbody></table>`;
const lichSu=ls=>`<ol class="ro-ls">${ls.map(x=>`<li>${t(x.v)}<small>${x.t} · ${t(x.ai)}</small></li>`).join('')}</ol>`;

// bảng món con của một rổ: dùng ở chi tiết rổ, tra cứu, dòng mở rộng của Đơn vị, màn điện thoại
function bangMon(r,gon){const ds=mon(r);return`<div class="ro-cuon"><table class="ro-t"><thead><tr><th>Món con</th>${gon?'':'<th>Hạn gần nhất</th>'}<th class="n">Nguyên seal</th><th class="n">Đã dùng</th><th class="n">Trong kho</th><th>Đang ở ngoài</th></tr></thead><tbody>${ds.map(it=>{const k=r.kho.filter(x=>x.it===it),n=ngoai(r,it),h=[...k].sort((a,b)=>thuTu(a)-thuTu(b))[0];
 return`<tr><td data-l="Món con"><b>${t(tenMon(r,it))}</b><small>${it}</small></td>${gon?'':`<td data-l="Hạn gần nhất">${h&&h.hsd||'–'}</td>`}<td class="n" data-l="Nguyên seal">${tong(k,x=>x.tt===TT[0])}</td><td class="n" data-l="Đã dùng">${tong(k,x=>x.tt===TT[1])}</td><td class="n" data-l="Trong kho"><b>${tong(k)}</b></td><td data-l="Đang ở ngoài">${n.length?huy(gomNoi(n),'v'):'–'}</td></tr>`}).join('')}</tbody>
 <tfoot><tr><td>Cộng ${ds.length} món con</td>${gon?'':'<td></td>'}<td class="n">${tong(r.kho,x=>x.tt===TT[0])}</td><td class="n">${tong(r.kho,x=>x.tt===TT[1])}</td><td class="n"><b>${tong(r.kho)}</b></td><td>${tong(ngoai(r))} món</td></tr></tfoot></table></div>`}
const trangThai=r=>tong(r.kho)?huy('Trong kho','x'):ngoai(r).length?huy('Đang ở ngoài hết','v'):huy('Rổ trống','');

/* ---------- trang chi tiết rổ ---------- */
let tab='mon';
function trangRo(r){const V=vung(),n=ngoai(r),hienPx=phieuCua(r);
 const dot=[...r.kho,...n].reduce((o,x)=>{const k=x.d+'|'+x.it;(o[k]??={d:x.d,it:x.it,hsd:x.hsd,k:0,n:0})[x.noi?'n':'k']+=x.q;return o},{});
 const than={mon:()=>bangMon(r),
  dot:()=>`<div class="ro-cuon"><table class="ro-t"><thead><tr><th>Ngày nhập</th><th>Món con</th><th>Hạn dùng</th><th class="n">Trong kho</th><th class="n">Ở ngoài</th></tr></thead><tbody>${Object.values(dot).map(x=>`<tr><td data-l="Ngày nhập">${x.d}</td><td data-l="Món con"><b>${t(tenMon(r,x.it))}</b><small>${x.it}</small></td><td data-l="Hạn dùng">${x.hsd||'–'}</td><td class="n" data-l="Trong kho">${x.k}</td><td class="n" data-l="Ở ngoài">${x.n}</td></tr>`).join('')}</tbody></table></div><p class="ro-g">Khi xuất, hệ thống lấy đợt hết hạn sớm nhất trước. Hàng trả về giữ nguyên ngày nhập gốc.</p>`,
  px:()=>hienPx.length?`<div class="ro-cuon"><table class="ro-t"><thead><tr><th>Phiếu</th><th>Nơi nhận</th><th class="n">Đã xuất</th><th class="n">Chưa trả</th><th></th></tr></thead><tbody>${hienPx.map(p=>`<tr data-ro="di|/ro/phieu/${p.id}" class="ro-bam"><td data-l="Phiếu"><b>${p.id}</b><small>${LOAI[p.l][0]}</small></td><td data-l="Nơi nhận">${t(p.con.length?gomNoi(p.con):p.noi)}</td><td class="n" data-l="Đã xuất">${Object.values(p.xuat).reduce((a,b)=>a+b,0)}</td><td class="n" data-l="Chưa trả">${tong(p.con)}</td><td>${ttPhieu(p)}</td></tr>`).join('')}</tbody></table></div>`:'<p class="ro-g">Chưa có phiếu nào lấy hàng từ rổ này.</p>',
  ls:()=>lichSu(r.ls)};
 V.innerHTML=`<div class="rfc">${vun([dsDonVi(),'Đơn vị'],r.ten+' · '+r.id)}
 <section class="ro-toi"><span class="ro-ic">${RO_SVG}</span><div class="ro-dan"><small>RFID chung · 1 thẻ cho cả rổ</small><h1>${t(r.ten)} · ${r.id}</h1><p>${r.epc}</p><p>${t(r.kv)}</p></div>${trangThai(r)}</section>
 <section class="ro-so"><div><span>Trong kho</span><b>${tong(r.kho)}</b><small>món</small></div><div><span>Đang ở ngoài</span><b>${tong(n)}</b><small>${t(gomNoi(n))||'không có'}</small></div><div><span>Món con</span><b>${mon(r).length}</b><small>phân loại</small></div><div><span>Thẻ RFID</span><b>1</b><small>dán ở rổ</small></div></section>
 <div class="ro-nut">${nut('moxuat|studio|'+r.id,'Xuất studio','p')}${nut('moxuat|muon|'+r.id,'Cho mượn')}${nut('moxuat|vc|'+r.id,'Vận chuyển')}${nut('nhapthem|'+r.id,'＋ Nhập bổ sung')}${nut('excel|'+r.id,'Xuất Excel')}<i></i>${nut('giam|mat|'+r.id,'Báo thất lạc')}${nut('giam|huy|'+r.id,'Tiêu hủy','d')}</div>
 <section class="ro-the"><div class="ro-tab">${[['mon','Món con'],['dot','Đợt nhập'],['px','Phiếu xuất ('+hienPx.length+')'],['ls','Lịch sử']].map(([k,v])=>`<button type="button" data-ro="tab|${k}" class="${k===tab?'on':''}">${v}</button>`).join('')}</div>${than[tab]()}</section></div>`;
 document.title=r.id+' – Prototype'}

/* ---------- trang chi tiết phiếu ---------- */
const ttPhieu=p=>p.cho?huy('Chờ duyệt','c'):p.con.length?huy(Object.keys(p.tra).length?'Đã trả một phần':({studio:'Đang ở studio',muon:'Đang mượn',vc:'Đang giao'})[p.l],'v'):huy('Đã trả đủ','x');
let trave=false,quetDung=false;
function trangPhieu(p){const V=vung(),r=roi(p.ro),its=Object.keys(p.xuat),tx=Object.values(p.xuat).reduce((a,b)=>a+b,0),tr_=Object.values(p.tra).reduce((a,b)=>a+b,0);
 const hang={};p.con.forEach(x=>{const k=x.it+'|'+x.noi;(hang[k]??={it:x.it,noi:x.noi,a:0,q:0});hang[k].q+=x.q;if(x.tt===TT[0])hang[k].a+=x.q});const H=Object.values(hang);
 const tongVe=()=>H.reduce((a,h,i)=>a+(Q['a'+i]||0)+(Q['b'+i]||0),0);
 V.innerHTML=`<div class="rfc">${vun([dsPhieu(p.l),LOAI[p.l][0]],p.id)}
 <section class="ro-the"><header class="ro-dau"><div><h1>${p.id} · ${t(p.noi)}</h1><p>Lấy từ <a data-ro="di|/ro/${r.id}">${t(r.ten)} · ${r.id}</a> · ${p.t} · ${t(p.ai)}${p.han?' · hạn '+t(p.han):''}${p.gc?' · '+t(p.gc):''}</p></div>${ttPhieu(p)}</header>
 ${p.cho?`<div class="ro-cuon"><table class="ro-t"><thead><tr><th>Món yêu cầu</th><th>Tình trạng</th><th class="n">Số lượng</th></tr></thead><tbody>${p.yc.map(y=>`<tr><td data-l="Món yêu cầu"><b>${t(tenMon(r,y.it))}</b><small>${y.it}</small></td><td data-l="Tình trạng">${y.tt}</td><td class="n" data-l="Số lượng">${y.q}</td></tr>`).join('')}</tbody></table></div><p class="ro-g">Tồn kho chỉ trừ khi bàn giao.</p><div class="ro-nut">${nut('duyet|'+p.id,'Duyệt và bàn giao','p')}</div>`
 :`<div class="ro-cuon"><table class="ro-t"><thead><tr><th>Món con</th><th class="n">Đã xuất</th><th class="n">Đã trả</th><th class="n">Chưa trả</th><th>Đang ở đâu</th></tr></thead><tbody>${its.map(it=>{const c=p.con.filter(x=>x.it===it);return`<tr><td data-l="Món con"><b>${t(tenMon(r,it))}</b><small>${it}</small></td><td class="n" data-l="Đã xuất">${p.xuat[it]}</td><td class="n" data-l="Đã trả">${p.tra[it]||0}</td><td class="n" data-l="Chưa trả"><b>${tong(c)}</b></td><td data-l="Đang ở đâu">${c.length?huy(gomNoi(c),'v'):huy('Đã về kho','x')}</td></tr>`}).join('')}</tbody></table></div>
 <div class="ro-tien"><i style="width:${tx?tr_/tx*100:0}%"></i></div><p class="ro-g">Đã trả ${tr_}/${tx} món</p>
 ${p.con.length&&!trave?`<div class="ro-nut">${p.l==='studio'?nut('mochuyen|'+p.id,'Chuyển studio'):''}${nut('trave|1','Nhập lại kho','p')}</div>`:''}`}</section>
 ${trave&&p.con.length?`<section class="ro-the"><header class="ro-dau"><div><h2>Nhập lại kho</h2><p>Đếm hàng nhận về, ghi theo từng tình trạng. Trả thiếu cũng được, phần còn lại vẫn nằm ở phiếu.</p></div></header>
 <div class="ro-cuon"><table class="ro-t"><thead><tr><th>Món con</th><th>Đang ở</th><th class="n">Chưa trả</th><th>Về nguyên seal</th><th>Về đã dùng</th></tr></thead><tbody>${H.map((h,i)=>`<tr><td data-l="Món con"><b>${t(tenMon(r,h.it))}</b><small>${h.it}</small></td><td data-l="Đang ở">${t(h.noi)}</td><td class="n" data-l="Chưa trả">${h.q}</td><td data-l="Về nguyên seal">${dem('a'+i,h.a)}</td><td data-l="Về đã dùng">${dem('b'+i,h.q)}</td></tr>`).join('')}</tbody></table></div>
 ${f1('Ghi chú',o1('gc',Q.gc||'','vd: 1 thỏi đã mở để quay'))}
 <div class="ro-quet ${quetDung?'ok':''}">${SONG}<span>${quetDung?`Đúng rổ <b>${t(r.ten)} · ${r.id}</b>`:'Quét thẻ của rổ để chắc là trả đúng rổ'}</span>${quetDung?'':nut('quettra','Giả lập quét rổ')}</div>
 <div class="ro-cuoi"><span id="roTom"></span>${nut('trave|','Hủy')}${nut('nhanve|'+p.id,'Xác nhận nhập lại kho','p','id="roOk"')}</div></section>`:''}
 <section class="ro-the"><header class="ro-dau"><h2>Lịch sử</h2></header>${lichSu(p.ls)}</section></div>`;
 trangPhieu.H=H;document.title=p.id+' – Prototype';
 sauDem=k=>{if(!trave)return;if(k){const i=k.slice(1),h=H[i];if(h&&(Q['a'+i]||0)+(Q['b'+i]||0)>h.q){const kia=(k[0]==='a'?'b':'a')+i;Q[kia]=h.q-Q[k];const e=$(`[data-rq="${kia}"]`);if(e)e.value=Q[kia]}}
  const n=tongVe(),b=$('#roOk'),th=[n?'':'số lượng',quetDung?'':'quét rổ'].filter(Boolean);$('#roTom').textContent=th.length?'Còn thiếu: '+th.join(', '):`Nhập lại ${n} món`;b.disabled=th.length>0};
 if(trave&&p.con.length)sauDem()}

/* ---------- form nhập rổ (web và điện thoại) ---------- */
let F=null,choForm=null;
const MAU=()=>({ten:'Rổ mi giả',kv:KV[0],sp:[{sp:'SP-0302',pl:['2mm','6mm','8mm'].map((n,i)=>({n,q:[10,6,4][i],tt:TT[0],hsd:''}))}]});
const formMoi=()=>({cu:null,epc:'',ten:'',kv:'',ngay:homnay(),mvd:'',gc:'',sp:[{sp:'',pl:[]}]});
const epcMoi=()=>'E2003412000000000000B'+String(S.ro.length+1).padStart(3,'0');
const coPL=n=>/\s+[x×*]\s*\d+$/i.test(n);
function formRo(el){choForm=el;F??=formMoi();const r=F.cu&&roi(F.cu);
 el.innerHTML=`<div class="rfc ro-form">
 <section class="ro-toi"><span class="ro-ic">${RO_SVG}</span><div class="ro-dan"><h1>${F.epc?(r?`${t(r.ten)} · ${r.id}`:'Rổ mới'):'Quét thẻ dán ở rổ'}</h1><p>${F.epc||'Cả rổ chỉ dùng 1 thẻ, từng món bên trong không cần dán tem'}</p></div>${F.epc?nut('boquet','‹ Chọn lại thẻ','toi'):`<div class="ro-gl">${nut('quetro|moi','＋ Giả lập quét rổ mới','toi')}${S.ro.slice(0,2).map(x=>nut('quetro|'+x.id,`＋ Giả lập quét ${t(x.ten)} (đã có)`,'toi')).join('')}</div>`}</section>
 ${r?`<section class="ro-bao"><b>Rổ này đã có trong hệ thống: nhập bổ sung.</b> Giữ nguyên thẻ và mã món con, chỉ ghi thêm một đợt nhập mới. Hiện còn ${tong(r.kho)} món trong kho.${bangMon(r,1)}</section>`:''}
 <div class="ro-2"><section class="ro-the"><header class="ro-dau"><h2>Sản phẩm trong rổ</h2><span class="ro-g" id="roDem"></span></header>
 ${F.sp.map((s,i)=>`<div class="ro-sp"><div class="ro-spd">${f1('Sản phẩm đã import',chon('sp.'+i,SP.map(x=>[x[0],x[1]+' · '+x[2]]),s.sp,'Chọn từ danh sách'),1)}${F.sp.length>1?`<button type="button" class="ro-x" data-ro="bosp|${i}" title="Bỏ sản phẩm này">×</button>`:''}</div>
  <div class="ro-pld"><b>Phân loại · sản phẩm con</b><small>${s.pl.length?s.pl.length+' sản phẩm con':'Mỗi phân loại một mã'}</small></div>
  <div class="ro-pl ro-plh${s.pl.length?'':' ro-plm'}"><span>Phân loại</span><span>Số lượng</span><span>Tình trạng</span><span>Hạn dùng</span><span></span></div>
  ${s.pl.map((x,j)=>`<div class="ro-pl"><span class="ro-ten"><input class="ro-i" data-ri="pl.${i}.${j}.n" value="${t(x.n)}" aria-label="Phân loại"><small>${s.sp?maXem(s.sp,x.n,i,j):'Chọn sản phẩm để có mã'}</small></span><input class="ro-i n" type="number" min="1" data-ri="pl.${i}.${j}.q" value="${x.q}" aria-label="Số lượng">${chon(`pl.${i}.${j}.tt`,TT,x.tt)}${o1(`pl.${i}.${j}.hsd`,x.hsd,'dd/mm/yyyy','aria-label="Hạn dùng"')}<button type="button" class="ro-x" data-ro="bopl|${i}|${j}" title="Bỏ phân loại này">×</button></div>`).join('')}
  <div class="ro-pl ro-plm"><input class="ro-i" id="roN${i}" data-rk="${i}" placeholder="2mm, 6mm, 8mm…" aria-label="Phân loại mới"><input class="ro-i n" id="roQ${i}" data-rk="${i}" type="number" min="1" value="1" aria-label="Số lượng mới">${nut('thempl|'+i,'＋ Thêm')}</div></div>`).join('')}
 ${nut('themsp','＋ Thêm sản phẩm khác vào rổ','r')}</section>
 <section class="ro-the"><header class="ro-dau"><h2>Nhận hàng</h2></header>${f1('Tên rổ',o1('ten',r?r.ten:F.ten,'vd: Rổ son',r?'disabled':''),1)}${f1('Khu vực',r?o1('kv',r.kv,'','disabled'):chon('kv',KV,F.kv,'Chưa chọn khu vực'),1)}${f1('Ngày nhận',o1('ngay',F.ngay,'dd/mm/yyyy'),1)}${f1('Mã vận đơn nhận',o1('mvd',F.mvd,'GHN123456789'))}${f1('Ghi chú',o1('gc',F.gc,''))}</section></div>
 <div class="ro-cuoi ro-dinh"><span id="roTom"></span>${nut('huyform','Hủy')}${nut('nhapkho','Xác nhận nhập kho','p','id="roOk"')}</div></div>`;tomForm()}
// mã xem trước: đã có thì dùng lại, chưa có thì số kế tiếp
function maXem(sp,n,i,j){const d=S.ma[sp]||[],k=d.findIndex(x=>bo(x)===bo(n));if(k>=0)return`${sp}-${so(k+1)} · mã đã có`;
 const moi=[];F.sp.forEach(s=>s.sp===sp&&s.pl.forEach(x=>{if(!d.some(y=>bo(y)===bo(x.n))&&!moi.includes(bo(x.n)))moi.push(bo(x.n))}));return`${sp}-${so(d.length+moi.indexOf(bo(n))+1)} · mã mới`}
function tomForm(){const n=F.sp.reduce((a,s)=>a+s.pl.reduce((b,x)=>b+x.q,0),0),k=F.sp.reduce((a,s)=>a+s.pl.length,0),th=[];
 if(!F.epc)th.push('thẻ của rổ');if(F.sp.some(s=>!s.sp))th.push('sản phẩm');if(F.sp.some(s=>!s.pl.length))th.push('phân loại');if(!F.cu&&!F.ten.trim())th.push('tên rổ');if(!F.cu&&!F.kv)th.push('khu vực');
 const a=$('#roDem'),b=$('#roTom'),o=$('#roOk');if(a)a.textContent=`${n} món · ${k} phân loại · 1 thẻ`;if(b)b.textContent=th.length?'Còn thiếu: '+th.join(', '):`Sẽ nhập ${n} món vào 1 rổ`;if(o)o.disabled=th.length>0;return th}

/* ---------- chọn món trong rổ, gắn vào các trang xuất có sẵn của hệ thống ---------- */
let P=null;                          // {l, ro}
const dongChon=()=>{const r=P&&P.ro&&roi(P.ro);if(!r)return[];return mon(r).flatMap(it=>TT.map(tt=>({it,tt,q:Q[it+'|'+tt]||0}))).filter(x=>x.q)};
function chonMon(){const e=$('#roChon');if(!e)return;const r=P.ro&&roi(P.ro);
 if(!r){e.innerHTML=`<div class="rfc ro-trong">${SONG}<p><b>Quét thẻ riêng hoặc quét rổ</b></p><p class="ro-g">Quét rổ thì hiện danh sách món bên trong để chọn số lượng.</p><div class="ro-nut g">${S.ro.slice(0,3).map(x=>nut('quetchon|'+x.id,`＋ Giả lập quét ${t(x.ten)}`)).join('')}</div><div class="ro-tim">${o1('timmon','','Không nhớ món ở rổ nào? Gõ tên món','autocomplete="off"')}<div id="roTim"></div></div></div>`;return}
 const d=mon(r).flatMap(it=>TT.map(tt=>({it,tt,c:tong(r.kho,x=>x.it===it&&x.tt===tt)}))).filter(x=>x.c);
 e.innerHTML=`<div class="rfc ro-kh"><header class="ro-dau"><div><h2>${t(r.ten)} · ${r.id}</h2><p>${r.epc} · còn ${tong(r.kho)} món</p></div><button type="button" class="ro-x" data-ro="bochon" title="Bỏ rổ này">×</button></header>
 <div class="ro-cuon"><table class="ro-t"><thead><tr><th>Món con</th><th>Tình trạng</th><th class="n">Còn</th><th>Lấy ra</th></tr></thead><tbody>${d.map(x=>`<tr><td data-l="Món con"><b>${t(tenMon(r,x.it))}</b><small>${x.it}</small></td><td data-l="Tình trạng">${x.tt}</td><td class="n" data-l="Còn">${x.c}</td><td data-l="Lấy ra">${dem(x.it+'|'+x.tt,x.c)}</td></tr>`).join('')||'<tr><td colspan="4">Rổ này đang trống.</td></tr>'}</tbody></table></div><p class="ro-g">Thẻ RFID ở lại rổ. Món lấy ra không mang theo tem.</p></div>`;sauDem=tomXuat;tomXuat()}
const nutGui=()=>$$('button',vung()).filter(b=>!b.closest('.rfc')).find(b=>b.dataset.ro==='gui'||/^(Mang ra \d|Gửi yêu cầu|Tạo phiếu vận chuyển|Xuất \d)/.test(chu(b)));
function noiNhan(){const V=vung();if(P.l==='vc')return'?';if(P.l==='xk'){const s=$('select',V);return s&&s.selectedIndex>0?s.options[s.selectedIndex].text:''}
 const c=$$('[role=combobox]',V).filter(x=>!x.closest('.rfc'))[0],x=chu(c);return/^(Chọn|Tìm|Gõ)/.test(x)?'':STU.find(y=>P.l==='studio'&&x.startsWith(y))||x}
function tomXuat(){if(!P||!$('#roChon'))return;const r=P.ro&&roi(P.ro),b=nutGui();if(!b)return;b.dataset.goc??=chu(b);
 const gc=b.parentElement&&$$('span',b.parentElement).find(x=>/^(Còn thiếu|Sẵn sàng)/.test(chu(x)));
 if(!r){if(b.dataset.ro){delete b.dataset.ro;b.lastChild.textContent=b.dataset.goc;b.disabled=P.l!=='vc'}return}
 const n=tong(dongChon()),noi=noiNhan(),th=[];if(!noi)th.push({studio:'vị trí studio',muon:'người mượn',xk:'lý do'}[P.l]);if(!n)th.push('số lượng món');
 b.dataset.ro='gui';b.disabled=th.length>0;const ten={studio:`Mang ra ${n} món`,muon:`Gửi yêu cầu ${n} món`,vc:`Tạo phiếu ${n} món`,xk:`Xuất ${n} món`}[P.l];if(chu(b)!==ten)b.textContent=ten;if(gc)gc.textContent=th.length?'Còn thiếu: '+th.join(', '):'Sẵn sàng';
 $$('h3,[data-slot=card-title],p',vung()).filter(x=>!x.closest('.rfc')).forEach(x=>{const c=chu(x);if(/^\d+ đơn vị sẽ mang ra|^\d+ món sẽ mang ra/.test(c))x.textContent=`${n} món sẽ mang ra`;else if(/^Đơn vị cần xuất|^Món cần xuất/.test(c))x.textContent=`Món cần xuất (${n})`;else if(/^Đã quét \(/.test(c))x.textContent='Đã quét (1 rổ)';else if(/^\d+ sản phẩm · \d+ (đơn vị|món)/.test(c))x.textContent=`1 sản phẩm · ${n} món (tối đa 200)`;else if(/^\d+ (đơn vị|món) · \d+ sản phẩm$/.test(c))x.textContent=`${n} món · 1 sản phẩm`})}

/* ---------- chèn vào trang có sẵn ---------- */
const cho=(html,mocCuoi,truoc)=>{const d=document.createElement('div');d.className='ro-chen';d.innerHTML=html;mocCuoi.parentElement.insertBefore(d,truoc?mocCuoi:mocCuoi.nextSibling);return d};
const la=(re,r=vung())=>$$('*',r).find(e=>!e.children.length&&re.test(e.textContent.trim()));
// thêm dòng vào bảng của hệ thống theo tên cột
function hang(tb,o,mo_){const th=[...tb.tHead.rows[0].cells],b=tb.tBodies[0],m=[...b.rows].find(x=>x.cells.length===th.length&&!x.matches('.ro-hang')),r=document.createElement('tr');r.className=(m?m.className:'border-b')+' ro-hang';if(mo_)r.dataset.ro=mo_;
 th.forEach((h,i)=>{const d=document.createElement('td');d.className=m?m.cells[i].className:'p-3 text-sm align-middle';const k=Object.keys(o).find(k=>k&&chu(h).startsWith(k));d.innerHTML=k?o[k]:(chu(h)&&i?'–':'');r.append(d)});
 const g=tb.parentElement.parentElement;$$('p,td,div',g).filter(x=>!x.children.length&&/^(Không có|Chưa có)/.test(chu(x))).forEach(x=>{const y=x.closest('tr')||x.closest('.border-dashed')||x;y.remove()});$$('footer *',g).filter(x=>!x.children.length&&/· tổng \d+$/.test(chu(x))).forEach(x=>x.textContent=x.textContent.replace(/\d+$/,n=>+n+1));b.insertBefore(r,$$('.ro-hang',b).pop()?.nextSibling||b.firstChild);return r}
const oTen=(a,b)=>`<div class="rfc ro-ot"><span class="ro-ic">${RO_SVG}</span><span><b>${t(a)}</b><small>${b}</small></span></div>`;
const cong=(e,n)=>{if(e)e.textContent=+e.textContent.replace(/\D/g,'')+n};

function sau(u,q){
 if(!WEB)return;const V=vung();if(q){P=null;if(q.get('canh'))canh(q.get('canh'))}
 const coRo=q&&q.get('ro');
 if(/\/(waiting|tags)\/new$/.test(u)){const f=$('form',V);if(!f)return;
  if(q){F=null;sau.chung=q.get('kieu')==='chung';if(sau.chung){F=formMoi();if(coRo&&roi(coRo)){const r=roi(coRo);Object.assign(F,{cu:r.id,epc:r.epc})}else if(q.get('mau'))Object.assign(F,{epc:epcMoi(),...MAU()})}}
  const c=sau.chung,d=cho(`<div class="rfc ro-kieu" role="radiogroup" aria-label="Kiểu thẻ"><button type="button" role="radio" aria-checked="${!c}" data-ro="kieu|" class="${c?'':'on'}"><b>RFID riêng</b><small>1 món = 1 thẻ · túi, quần áo, đồ giá trị cao</small></button><button type="button" role="radio" aria-checked="${c}" data-ro="kieu|1" class="${c?'on':''}"><b>RFID chung</b><small>1 rổ = 1 thẻ · son, mi giả, đồ nhỏ số lượng nhiều</small></button></div><div id="roForm"></div>`,f,true);
  f.style.display=c?'none':'';const p=$$('p',V).find(x=>/phiên này/.test(x.textContent));if(p)p.style.display=c?'none':'';if(c)formRo($('#roForm',d));return}
 if(/\/search$/.test(u)){const o=$$('input,textarea',V).filter(i=>/^EPC/.test(i.ariaLabel||'')),the_=$$('main>div',root).filter(x=>/EPC/.test(chu(x)))[1];
  sau.tra=coRo||(q?'':sau.tra);const r=sau.tra&&roi(sau.tra);
  if(the_){if(r)setTimeout(()=>o.forEach(i=>{i.value=r.epc;i.setAttribute('value',r.epc)}),0);
   const d=cho(r?`<div class="rfc"><section class="ro-the"><header class="ro-dau"><div class="ro-ot"><span class="ro-ic">${RO_SVG}</span><span><b>${t(r.ten)} · ${r.id}</b><small>RFID chung · ${t(r.kv)}</small></span></div>${trangThai(r)}</header><p class="ro-g">Thẻ này là của một rổ. Bên trong có ${mon(r).length} món con:</p>${bangMon(r)}<div class="ro-nut">${nut('di|/ro/'+r.id,'Xem chi tiết rổ','p')}${nut('moxuat|studio|'+r.id,'Xuất studio')}${nut('nhapthem|'+r.id,'Nhập bổ sung')}</div></section></div>`
    :`<div class="rfc ro-nut">${S.ro.slice(0,3).map(x=>nut('tra|'+x.id,`＋ Giả lập quét ${t(x.ten)} · ${x.id}`)).join('')}</div>`,the_);d.style.marginTop='16px';
   if(r){let s=d.nextElementSibling;while(s){s.style.display='none';s=s.nextElementSibling}}}return}
 const l=/\/studio-checkouts\/new$/.test(u)?'studio':/\/(loans|requests)\/new$/.test(u)?'muon':/\/shipments\/new$/.test(u)?'vc':/\/quick-export$/.test(u)?'xk':'';
 if(l){const e=la(/^(Chưa có đơn vị nào|Không còn đơn vị nào)/)||la(/^Quét thẻ để bắt đầu/)?.parentElement;if(!e)return;
  if(!P||P.l!==l){Q={};P={l,ro:coRo&&roi(coRo)?roi(coRo).id:''}}
  if(q&&q.get('lay'))Q['SP-0301-02|'+TT[0]]=+q.get('lay');
  const d=cho('<div id="roChon"></div>',e);e.style.display='none';chonMon();setTimeout(tomXuat,0);return}
 if(/\/(units|tags)$/.test(u)){const tb=$('table',V);if(!tb)return;
  S.ro.forEach(r=>hang(tb,{'Sản phẩm':oTen(r.ten+' · '+r.id,r.epc+' · '+mon(r).length+' món con, bấm để xem'),'Trạng thái':`<span class="rfc">${trangThai(r)}</span>`,'Kho':'Kho Lucky','PIC chính':'LUCKY','Phân loại':mon(r).map(i=>t(tenMon(r,i))).join(', '),'Thương hiệu':[...new Set(mon(r).map(i=>hieu(r.ten2[i].sp)))].join(', '),'Đơn vị':`<b>${tong(r.kho)} món</b>`,'Ghi chú tình trạng':`${tong(r.kho,x=>x.tt===TT[0])} nguyên seal, ${tong(r.kho,x=>x.tt===TT[1])} đã dùng`,'Người gán':t(r.ls.at(-1).ai),'Thao tác':'<span class="rfc ro-mui">›</span>'},'moro|'+r.id));
  const h=$('h1',V)?.parentElement,c=h&&$$('p,span',h).find(x=>/thẻ đã gán|\d+ thẻ/.test(chu(x)));if(c&&!/trong rổ/.test(c.textContent))c.textContent+=` · ${S.ro.reduce((a,r)=>a+tong(r.kho),0)} món trong ${S.ro.length} rổ`;return}
 if(/\/audit$/.test(u)){const tb=$('table',V);if(tb)nhatKy().forEach(({r,x,n},i)=>hang(tb,{'Thời gian':`<b style="font-weight:400">${x.t}</b><br><small>${x.den===KHO?'vào kho':x.tu===KHO?'ra kho':'tồn không đổi'}</small>`,'Người':`<b style="font-weight:500">${t(x.ai)}</b>`,'Nội dung':`<div class="rfc"><b style="font-weight:500">Rổ RFID chung · ${x.nv}</b><small>${t(r.ten)} · ${r.id}</small></div>`,'Yêu cầu':`<div class="rfc"><details class="ro-dt"${i?'':' open'}><summary>${n} món: ${t(x.tu)} → ${t(x.den)}</summary>${bangCt(r,x)}</details></div>`}));return}
 const dl=Object.keys(LOAI).find(k=>new RegExp('/'+LOAI[k][2]+'$').test(u));
 if(dl){const tb=$('table',V);if(tb)S.px.filter(p=>p.l===dl).forEach(p=>{const r=roi(p.ro),n=tong(p.con),mc=`${tong(p.yc)} món từ ${t(r.ten)}`,tt=`<span class="rfc">${ttPhieu(p)}</span>`;
   hang(tb,{'Sản phẩm':oTen(p.id+' · '+p.yc.map(y=>y.q+' '+tenMon(r,y.it)).join(', '),'Từ '+t(r.ten)+' · '+r.id+' · chưa trả '+n),'Mã':`<b>${p.id}</b>`,'Đơn vị':dl==='studio'?tt+` ${n} món`:mc,'Vị trí':t(gomNoi(p.con)||p.noi),'Trạng thái':tt,'Người mượn':t(p.noi),'Người nhận':t(p.noi),'Lý do':t(p.gc||'–'),'Ra từ':p.t,'Tạo lúc':p.t,'Hạn':t(p.han||'–'),'Ghi chú':t(p.gc||'–'),'Người duyệt':p.cho?'–':t(p.ai),'Thao tác':'<span class="rfc ro-mui">›</span>'},'di|/ro/phieu/'+p.id)});return}
 if(/\/samples\/[^/]+$/.test(u)){const ten=$$('h1,h2',V).map(chu),s=SP.find(x=>ten.includes(x[1])),sc=la(/^Danh sách thẻ EPC/)?.closest('section');if(!s||!sc)return;
  const co=S.ro.flatMap(r=>mon(r).filter(i=>r.ten2[i].sp===s[0]).map(it=>({r,it})));if(!co.length)return;const tg=co.reduce((a,x)=>a+tong(x.r.kho,y=>y.it===x.it),0);
  cho(`<div class="rfc"><section class="ro-the"><header class="ro-dau"><div><h2>Tồn theo phân loại (RFID chung)</h2><p>${co.length} phân loại, nằm trong ${new Set(co.map(x=>x.r.id)).size} rổ</p></div><span>Tồn kho: <b>${tg}</b></span></header><div class="ro-cuon"><table class="ro-t"><thead><tr><th>Phân loại</th><th>Rổ</th><th class="n">Nguyên seal</th><th class="n">Đã dùng</th><th class="n">Trong kho</th><th>Đang ở ngoài</th></tr></thead><tbody>${co.map(({r,it})=>{const k=r.kho.filter(x=>x.it===it),n=ngoai(r,it);return`<tr class="ro-bam" data-ro="di|/ro/${r.id}"><td data-l="Phân loại"><b>${t(tenMon(r,it))}</b><small>${it}</small></td><td data-l="Rổ">${t(r.ten)} · ${r.id}</td><td class="n" data-l="Nguyên seal">${tong(k,x=>x.tt===TT[0])}</td><td class="n" data-l="Đã dùng">${tong(k,x=>x.tt===TT[1])}</td><td class="n" data-l="Trong kho"><b>${tong(k)}</b></td><td data-l="Đang ở ngoài">${n.length?huy(gomNoi(n),'v'):'–'}</td></tr>`}).join('')}</tbody></table></div></section></div>`,sc,true);return}
 const k=S.ro.reduce((a,r)=>a+tong(r.kho),0),n=S.ro.reduce((a,r)=>a+tong(ngoai(r)),0),mat=S.ro.reduce((a,r)=>a+r.mat,0),cg=x=>S.ro.reduce((a,r)=>a+r[x],0);
 if(/\/stock$/.test(u)){const the=x=>{const e=la(x);return e&&$('b',e.parentElement)};
  const a=the(/^Đang trong kho$/);if(!a)return;const cu=+chu(a);cong(a,k);cong(the(/^Đã xuất, chưa về$/),n);cong(the(/^Thất lạc$/),mat);cong(the(/^Tổng đang theo dõi$/),k+n+mat);
  const so2=(v,re,n)=>{const e=$$('*',v).filter(z=>re.test(chu(z))&&/\d$/.test(chu(z))).pop(),c=e&&($$('*',e).filter(z=>!z.children.length&&/^[+−-]?\d+$/.test(chu(z))).pop());if(c){const s=chu(c)[0];c.textContent=(/[+−-]/.test(s)?s:'')+(+chu(c).replace(/\D/g,'')+n)}};
  let ds=la(/^Đối soát tồn trong kỳ/);while(ds&&!/Tồn cuối kỳ/.test(chu(ds)))ds=ds.parentElement;
  if(ds)[[/^Nhập mới/,'vao'],[/^Nhập lại kho/,'ve'],[/^Xuất kho/,'ra'],[/^Tiêu hủy/,'huy']].forEach(([re,x])=>so2(ds,re,cg(x))),so2(ds,/^Tồn cuối kỳ/,k);
  let ng=la(/^Trong 30 ngày qua/);while(ng&&!/Tiêu hủy/.test(chu(ng)))ng=ng.parentElement;if(ng)[[/^Nhập mới/,'vao'],[/^Nhập lại kho/,'ve'],[/^Xuất kho/,'ra'],[/^Tiêu hủy/,'huy']].forEach(([re,x])=>so2(ng,re,cg(x)));
  const os=la(/^\d+ ở studio ·/);if(os){const d=l=>S.px.filter(p=>p.l===l).reduce((a,p)=>a+tong(p.con),0),m=[d('studio'),d('muon'),d('vc')];let i=0;os.textContent=os.textContent.replace(/\d+/g,x=>+x+m[i++])}
  const l4=a.closest('button')?.parentElement;if(l4)cho(`<div class="rfc"><section class="ro-the"><header class="ro-dau"><div><h2>Đếm theo món, không đếm theo thẻ</h2><p>${cu} món có thẻ riêng hoặc không thẻ + ${k} món trong ${S.ro.length} rổ = <b>${cu+k} món</b></p></div></header><div class="ro-cuon"><table class="ro-t"><thead><tr><th>Rổ RFID chung</th><th class="n">Món con</th><th class="n">Trong kho</th><th class="n">Ở ngoài</th><th class="n">Thẻ RFID</th></tr></thead><tbody>${S.ro.map(r=>`<tr class="ro-bam" data-ro="di|/ro/${r.id}"><td data-l="Rổ"><b>${t(r.ten)}</b><small>${r.id}</small></td><td class="n" data-l="Món con">${mon(r).length}</td><td class="n" data-l="Trong kho"><b>${tong(r.kho)}</b></td><td class="n" data-l="Ở ngoài">${tong(ngoai(r))}</td><td class="n" data-l="Thẻ RFID">1</td></tr>`).join('')}</tbody></table></div></section></div>`,l4).style.marginTop='16px';
  const tb=$$('table',V).filter(x=>!x.closest('.rfc')).pop();if(tb)nhatKy().filter(y=>y.dau).slice(0,6).forEach(({r,x,n,dau})=>hang(tb,{'Thời gian':`<b>${x.t}</b><br><small>Kho Lucky</small>`,'Sản phẩm':oTen(r.ten+' · '+r.id,bangCt(r,x,1)),'Nghiệp vụ':x.nv,'Từ':t(x.tu+' → '+x.den),'Thay đổi':`<b style="color:${dau>0?'#15803d':'#c4291c'}">${dau>0?'+':'−'}${n}</b>`,'Tồn trước':`${x.sau-dau*n} → <b>${x.sau}</b>`,'Người thực hiện':t(x.ai)},'di|/ro/'+r.id));return}
 if(u===VAI[vai]){const e=$$('*',V).find(x=>/^thẻ ?đang có trong kho|^đang có trong kho/.test(chu(x))&&x.children.length<3)||la(/đang có trong kho/);let h=e;while(h&&!/^\d+/.test(chu(h)))h=h.parentElement;if(!h)return;
  const c=$$('*',h).find(x=>!x.children.length&&/^\d+$/.test(chu(x)));if(!c)return;const cu=+chu(c);c.textContent=cu+k;$$('*',h).forEach(x=>{if(!x.children.length&&chu(x)==='thẻ')x.textContent='món'});
  const g=la(/^Thẻ RFID đã gán$/);if(g)cong($('b',g.parentElement)||g.nextElementSibling,S.ro.length);
  cho(`<div class="rfc"><button type="button" class="ro-dong" data-ro="di|/stock">${cu} món thẻ riêng + ${k} món trong ${S.ro.length} rổ${n?` · ${n} món của rổ đang ở ngoài`:''} ›</button></div>`,h.closest('.flex')||h)}
}

function trang(u,q){if(q&&q.get('canh'))canh(q.get('canh'));
 const m=u.match(/\/ro\/(phieu\/)?([\w-]+)$/);const x=m&&(m[1]?S.px.find(p=>p.id===m[2]):roi(m[2]));trave=!!(q&&q.get('trave'));quetDung=false;Q={};tab=q&&q.get('tab')||'mon';sauDem=()=>{};
 if(!x){vung().innerHTML=`<div class="rfc"><section class="ro-the"><h2>Không tìm thấy ${t(m?m[2]:'rổ')}</h2><p class="ro-g">Dữ liệu mẫu có thể đã được đặt lại.</p><div class="ro-nut">${nut('di|'+dsDonVi(),'Về danh sách đơn vị','p')}</div></section></div>`;return}
 m[1]?trangPhieu(x):trangRo(x);sau.hien=x;if(q&&q.get('chuyen'))setTimeout(()=>A.mochuyen(x.id),0)}
const menu=u=>{const m=u.match(/\/ro\/phieu\/([\w-]+)/),p=m&&S.px.find(x=>x.id===m[1]);return goc()+'/'+(p?LOAI[p.l][2]:'units')+'/x'};

/* ---------- hộp thoại ---------- */
let D={};
function hop(h){dongHop();const d=document.createElement('div');d.id='roHop';d.className='rfc';d.innerHTML=`<div class="ro-nen" data-ro="dong"></div><div class="ro-hop" role="dialog" aria-modal="true">${h}</div>`;document.body.append(d)}
const dongHop=()=>$('#roHop')?.remove();
function hopChuyen(p){const r=roi(p.ro),ds=[];p.con.forEach(x=>{const k=[x.it,x.noi,x.tt].join('|'),c=ds.find(y=>y.k===k);c?c.q+=x.q:ds.push({k,it:x.it,noi:x.noi,tt:x.tt,q:x.q})});
 D.mon=ds.some(x=>x.k===D.mon)?D.mon:ds[0].k;const c=ds.find(x=>x.k===D.mon);if(!D.den||D.den===c.noi)D.den=STU.find(s=>s!==c.noi);D.tt2??=c.tt;Q.ch=Math.max(1,Math.min(Q.ch||1,c.q));
 hop(`<h2>Chuyển sang studio khác</h2><p class="ro-g">Tồn kho không đổi, chỉ đổi nơi đang giữ hàng.</p>${f1('Món cần chuyển',chon('D.mon',ds.map(x=>[x.k,`${tenMon(r,x.it)} · ${x.tt} · ${x.noi} (${x.q})`]),D.mon))}
 <div class="ro-hai">${f1('Số lượng',dem('ch',c.q,1))}${f1('Chuyển đến',chon('D.den',STU.filter(s=>s!==c.noi),D.den))}</div>${f1('Tình trạng hiện tại',chon('D.tt2',c.tt===TT[1]?[TT[1]]:TT,D.tt2))}${f1('Ghi chú',o1('D.gc',D.gc||''))}
 <div class="ro-cuoi">${nut('dong','Hủy')}${nut('okchuyen|'+p.id,'Chuyển','p')}</div>`)}
function hopGiam(k,r){const ds=[];r.kho.forEach(x=>{const m=x.it+'|'+x.tt,c=ds.find(y=>y.k===m);c?c.q+=x.q:ds.push({k:m,it:x.it,tt:x.tt,q:x.q})});if(!ds.length)return nhan('Rổ đang trống');
 D.mon=ds.some(x=>x.k===D.mon)?D.mon:ds[0].k;const c=ds.find(x=>x.k===D.mon);Q.gi=Math.max(1,Math.min(Q.gi||1,c.q));
 hop(`<h2>${k==='mat'?'Báo thất lạc':'Tiêu hủy'} món trong ${t(r.ten)}</h2><p class="ro-g">Chỉ trừ số món bạn nhập. Rổ và thẻ RFID vẫn giữ nguyên.</p>${f1('Món',chon('D.mon',ds.map(x=>[x.k,`${tenMon(r,x.it)} · ${x.tt} (còn ${x.q})`]),D.mon))}${f1('Số lượng',dem('gi',c.q,1))}${f1('Lý do',o1('D.gc',D.gc||'',k==='mat'?'vd: kiểm kho thiếu':'vd: hết hạn'),1)}
 <div class="ro-cuoi">${nut('dong','Hủy')}${nut('okgiam|'+k+'|'+r.id,k==='mat'?'Báo thất lạc':'Tiêu hủy','d')}</div>`)}
function hopVC(){hop(`<h2>Thông tin phiếu vận chuyển</h2>${f1('Lý do',chon('D.ld',['Trả brand','Tặng / tiêu hao','Cho mượn'],D.ld||'Trả brand'))}${f1('Người nhận',o1('D.nn',D.nn||'','vd: Kho brand Dove'),1)}<div class="ro-cuoi">${nut('dong','Hủy')}${nut('okvc',`Tạo phiếu ${tong(dongChon())} món`,'p')}</div>`)}

/* ---------- xuất Excel ---------- */
const dongO=e=>(e?.innerText||'').split('\n').map(x=>x.trim()).filter(Boolean);
// Tồn kho: nhật ký ra / vào. Rổ tách mỗi phân loại một dòng; thẻ riêng lấy từ bảng đang hiện trên màn
function excelTon(){const rows=nhatKy().flatMap(({r,x,dau})=>x.ct.map(c=>[x.t,x.nv,'Theo rổ',`${r.ten} · ${r.id}`,r.epc,tenSP(r.ten2[c.it].sp),c.it,tenMon(r,c.it),c.tt,c.q,dau*c.q,x.tu,x.den,x.ai]));
 const tb=$$('table',vung()).filter(x=>!x.closest('.rfc')).pop(),ten=tb?$$('thead th',tb).map(chu):[],o=(tr,k)=>tr.cells[ten.findIndex(x=>x.startsWith(k))];
 if(tb)$$('tbody tr:not(.ro-hang):not(.ro-mo)',tb).filter(x=>x.cells.length===ten.length).forEach(tr=>{const sp=dongO(o(tr,'Sản phẩm')),ma=sp.find(x=>/^…?[0-9A-F]{6,}$/i.test(x))||'',[tu,den]=dongO(o(tr,'Từ')).join(' ').split(/\s*→\s*/),d=+(chu(o(tr,'Thay đổi')).replace(/[−–]/,'-').match(/-?\d+/)||[0])[0];
  rows.push([dongO(o(tr,'Thời gian'))[0]||'',chu(o(tr,'Nghiệp vụ')),'Từng món','',ma,sp[0]||'','','','',Math.abs(d),d,tu||'',den||'',chu(o(tr,'Người thực hiện'))])});
 xlsxDownload('ton-kho-nhat-ky.xlsx',{sheet:'Nhật ký ra vào kho',title:'Nhật ký ra / vào kho',head:['Thời gian','Nghiệp vụ','Quản lý','Rổ','Mã thẻ','Sản phẩm','Mã món con','Phân loại','Tình trạng','Số lượng','Thay đổi tồn','Từ','Đến','Người thực hiện'],rows,widths:[17,16,13,20,28,28,15,14,14,10,14,18,18,16]});nhan(`Đã tải file Excel, ${rows.length} dòng`)}
// Chi tiết rổ: tồn từng phân loại theo tình trạng, đợt nhập và nơi đang giữ
function excelRo(r){const rows=[...r.kho.map(x=>({...x,noi:KHO})),...ngoai(r)].sort((a,b)=>a.it.localeCompare(b.it)).map(x=>[r.id,r.ten,r.epc,tenSP(r.ten2[x.it].sp),x.it,tenMon(r,x.it),x.tt,x.q,x.noi,x.d,x.hsd||'']);
 if(!rows.length)return nhan('Rổ đang trống');xlsxDownload(`ro-${r.id}.xlsx`,{sheet:r.id,title:`Món con trong ${r.ten} · ${r.id}`,head:['Mã rổ','Tên rổ','Mã thẻ','Sản phẩm','Mã món con','Phân loại','Tình trạng','Số lượng','Đang ở','Ngày nhập','Hạn dùng'],rows,widths:[12,16,28,28,15,14,14,10,16,13,13]});nhan(`Đã tải file Excel, ${rows.length} dòng`)}

/* ---------- thao tác ---------- */
const xong=(u,m)=>{luu();di2(u);setTimeout(()=>nhan(m),250)};
const A={
 excel:id=>excelRo(roi(id)),di:u=>di2(u),dong:()=>dongHop(),tab:k=>{tab=k;trangRo(sau.hien)},
 buoc:(...a)=>{const d=+a.pop(),k=a.join('|');datSo(k,(Q[k]||0)+d)},
 kieu:c=>{sau.chung=!!c;$$('.ro-chen',vung()).forEach(e=>e.remove());sau(trU,null)},
 quetro:id=>{const r=id!=='moi'&&roi(id);Object.assign(F,r?{cu:r.id,epc:r.epc}:{cu:null,epc:epcMoi()});formRo(choForm)},
 boquet:()=>{F.cu=null;F.epc='';formRo(choForm)},
 themsp:()=>{F.sp.push({sp:'',pl:[]});formRo(choForm)},bosp:i=>{F.sp.splice(+i,1);formRo(choForm)},bopl:(i,j)=>{F.sp[i].pl.splice(+j,1);formRo(choForm)},
 thempl:i=>{const a=$('#roN'+i),b=$('#roQ'+i),q0=Math.max(1,Math.floor(+b.value)||1),ds=a.value.split(/[,;\n]/).map(s=>s.trim()).filter(Boolean);if(!ds.length)return a.focus();
  ds.forEach(n=>{const m=n.match(/^(.+?)\s+[x×*]\s*(\d+)$/i),x=m?m[1].trim():n,q=m?Math.max(1,+m[2]):q0,c=F.sp[i].pl.find(y=>bo(y.n)===bo(x));c?c.q+=q:F.sp[i].pl.push({n:x,q,tt:TT[0],hsd:''})});formRo(choForm);$('#roN'+i).focus()},
 huyform:()=>{F=null;if(WEB)history.length>1?history.back():di2(dsDonVi());else{choForm.dispatchEvent(new CustomEvent('ro-huy',{bubbles:true}))}},
 nhapkho:()=>{if(tomForm().length)return;const r=F.cu?roi(F.cu):moiRo(F),cu=!!F.cu,n=nhapRo(r,F);F=null;tab='mon';xong('/ro/'+r.id,`Đã nhập ${n} món vào ${r.ten}${cu?' (nhập bổ sung)':''}. Vẫn chỉ 1 thẻ RFID.`)},
 nhapthem:id=>di2((WEB&&vai==='admin'?'/tags':'/waiting')+'/new?kieu=chung&ro='+id),
 moxuat:(l,id)=>di2(tao(l)+'?ro='+id),
 tra:id=>{sau.tra=id;$$('.ro-chen',vung()).forEach(e=>e.remove());sau(trU,null)},
 quetchon:id=>{P.ro=id;Q={};chonMon()},bochon:()=>{P.ro='';Q={};chonMon();tomXuat()},
 gui:()=>{const r=roi(P.ro),d=dongChon();if(!d.length)return;if(P.l==='vc'){D={};return hopVC()}const noi=noiNhan(),V=vung(),i=$$('input',V).filter(x=>!x.closest('.rfc'));
  if(P.l==='xk'){let n=0;const ten=d.map(y=>{n+=y.q;lay(r.kho,x=>x.it===y.it&&x.tt===y.tt,y.q);return`${y.q} ${tenMon(r,y.it)} ${y.tt.toLowerCase()}`});r.ra+=n;ghi(r,`Xuất hẳn (${noi}): ${ten.join(', ')} → Ngoài kho`,{nv:'Xuất kho',tu:KHO,den:NGOAI,ct:d});return xong('/ro/'+r.id,`Đã xuất ${n} món, rổ còn ${tong(r.kho)} món`)}
  const h=i.find(x=>x.placeholder==='dd/mm/yyyy'),p=taoPhieu(P.l,r,d,{noi,han:h?h.value:'',gc:(i.at(-1)&&i.at(-1)!==h?i.at(-1).value:'')});xong('/ro/phieu/'+p.id,P.l==='muon'?`Đã gửi yêu cầu mượn ${tong(d)} món`:`Đã mang ra ${tong(d)} món, rổ còn ${tong(r.kho)} món`)},
 okvc:()=>{if(!(D.nn||'').trim())return nhan('Còn thiếu: người nhận');const r=roi(P.ro),d=dongChon(),p=taoPhieu('vc',r,d,{noi:D.nn.trim(),gc:D.ld||'Trả brand'});dongHop();xong('/ro/phieu/'+p.id,`Đã tạo phiếu ${p.id}, ${tong(d)} món`)},
 duyet:id=>{const p=S.px.find(x=>x.id===id),r=roi(p.ro),th=p.yc.find(y=>tong(r.kho,x=>x.it===y.it&&x.tt===y.tt)<y.q);if(th)return nhan(`Không đủ ${tenMon(r,th.it)} trong rổ`);giao(p);luu();trangPhieu(p);nhan(`Đã bàn giao, rổ còn ${tong(r.kho)} món`)},
 mochuyen:id=>{D={};Q={};hopChuyen(S.px.find(x=>x.id===id))},
 okchuyen:id=>{const p=S.px.find(x=>x.id===id),[it,noi,tt]=D.mon.split('|'),q=Q.ch;chuyen(p,it,noi,tt,q,D.den,D.tt2,D.gc||'');luu();dongHop();trangPhieu(p);nhan(`Đã chuyển ${q} món sang ${D.den}. Tồn kho không đổi.`)},
 trave:v=>{trave=!!v;quetDung=false;Q={};trangPhieu(sau.hien)},quettra:()=>{quetDung=true;trangPhieu(sau.hien)},
 nhanve:id=>{const p=S.px.find(x=>x.id===id),ds=trangPhieu.H.map((h,i)=>({it:h.it,noi:h.noi,a:Q['a'+i]||0,b:Q['b'+i]||0})).filter(x=>x.a+x.b),n=nhanVe(p,ds,Q.gc||'');trave=false;Q={};luu();trangPhieu(p);const r=roi(p.ro);nhan(`Đã nhập lại ${n} món, rổ còn ${tong(r.kho)} món`)},
 giam:(k,id)=>{D={};Q={};hopGiam(k,roi(id));D.k=k;D.r=id},
 okgiam:(k,id)=>{const r=roi(id),[it,tt]=D.mon.split('|'),q=Q.gi;if(!(D.gc||'').trim())return nhan('Còn thiếu: lý do');lay(r.kho,x=>x.it===it&&x.tt===tt,q);r[k]+=q;ghi(r,`${k==='mat'?'Báo thất lạc':'Tiêu hủy'} ${q} món: ${tenMon(r,it)} ${tt.toLowerCase()} · ${D.gc}`,{nv:k==='mat'?'Thất lạc':'Tiêu hủy',tu:KHO,den:NGOAI,ct:[{it,tt,q}]});luu();dongHop();trangRo(r);nhan(`Đã ghi nhận, rổ còn ${tong(r.kho)} món`)},
 moro:(id,el)=>{const r=roi(id),c=el.nextElementSibling;if(c&&c.matches('.ro-mo'))return c.remove();const tr=document.createElement('tr');tr.className='ro-mo';tr.innerHTML=`<td colspan="${el.cells.length}"><div class="rfc ro-molong">${bangMon(r)}<div class="ro-nut">${nut('di|/ro/'+r.id,'Xem chi tiết rổ','p')}${nut('moxuat|studio|'+r.id,'Xuất studio')}${nut('moxuat|muon|'+r.id,'Cho mượn')}${nut('nhapthem|'+r.id,'Nhập bổ sung')}</div></div></td>`;el.after(tr);
  const w=el.closest('.overflow-x-auto');if(w)$('.ro-molong',tr).style.width=Math.min(w.clientWidth-24,980)+'px'}
};
function datSo(k,v){const e=$(`[data-rq="${CSS.escape(k)}"]`);if(!e)return;const m=+e.max,i=k==='ch'||k==='gi'?1:0;Q[k]=Math.max(i,Math.min(m,Math.floor(v)||0));e.value=Q[k];sauDem(k)}
function gan(k,v){if(k==='gc'&&trave){Q.gc=v;return}
 if(k.startsWith('D.')){D[k.slice(2)]=v;if(k==='D.mon'){delete D.tt2;const p=$('[data-ro^="okchuyen"]');p?hopChuyen(S.px.find(x=>x.id===p.dataset.ro.split('|')[1])):hopGiam(D.k,roi(D.r))}return}
 if(k==='timmon'){const q=bo(v.trim()),e=$('#roTim');e.innerHTML=q?S.ro.flatMap(r=>mon(r).filter(i=>bo(tenMon(r,i)+' '+i+' '+tenSP(r.ten2[i].sp)).includes(q)).map(i=>`<button type="button" data-ro="quetchon|${r.id}"><b>${t(tenMon(r,i))}</b> · ở ${t(r.ten)} ${r.id} · còn ${tong(r.kho,x=>x.it===i)}</button>`)).join('')||'<p class="ro-g">Không có rổ nào chứa món này</p>':'';return}
 if(!F)return;const p=k.split('.');if(p[0]==='sp'){F.sp[p[1]].sp=v;return formRo(choForm)}
 if(p[0]==='pl'){const x=F.sp[p[1]].pl[p[2]];x[p[3]]=p[3]==='q'?Math.max(1,Math.floor(+v)||1):v}else F[k]=v;tomForm()}

const nutExcel=e=>{const b=WEB&&/\/stock$/.test(trU)&&e.target.closest('button');return b&&!b.closest('.rfc')&&/^Xuất Excel$/.test(chu(b))};
/* chặn ở pha đầu để phần bấm, gõ chung của prototype không xử lý trùng */
document.addEventListener('click',e=>{const c=e.target.closest('[data-ro]');if(nutExcel(e)){e.preventDefault();e.stopPropagation();return excelTon()}
 if(c){if(c.tagName==='TR'&&e.target.closest('button,a,[data-slot=checkbox]')&&e.target.closest('button,a,[data-slot=checkbox]')!==c&&!e.target.closest('.ro-mui'))return;
  e.preventDefault();e.stopPropagation();if(c.disabled)return;if(WEB&&lop.innerHTML)dong();const[k,...a]=c.dataset.ro.split('|');A[k]?.(...a,...(k==='moro'?[c]:[]));return}
 if(e.target.closest('.rfc'))e.stopPropagation();else if(P)setTimeout(tomXuat,60)},true);
document.addEventListener('input',e=>{const i=e.target;if(!i.closest('.rfc'))return;e.stopPropagation();if(i.dataset.ri&&i.tagName!=='SELECT')gan(i.dataset.ri,i.value)},true);
document.addEventListener('change',e=>{const i=e.target;if(!i.closest('.rfc')){if(P)setTimeout(tomXuat,0);return}e.stopPropagation();if(i.dataset.rq)datSo(i.dataset.rq,+i.value);else if(i.dataset.ri){gan(i.dataset.ri,i.value);if(/^pl\.\d+\.\d+\.n$/.test(i.dataset.ri))formRo(choForm)}},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape')dongHop();if(e.key==='Enter'){const i=e.target;if(i.dataset&&i.dataset.rk){e.preventDefault();e.stopPropagation();A.thempl(i.dataset.rk)}
  else if(WEB&&i.tagName==='INPUT'&&!i.closest('.rfc')){const r=roi(i.value.trim().toUpperCase());if(r&&P&&$('#roChon')){e.preventDefault();e.stopPropagation();i.value='';A.quetchon(r.id)}else if(r&&/\/search$/.test(trU)){e.preventDefault();e.stopPropagation();A.tra(r.id)}}}},true);

const st=document.createElement('style');st.textContent=`
.rfc{--p:#f2c200;--ink:#15181b;--mu:#59616a;--li:#e1dfd9;--ne:#f5f4f0;font-family:Roboto,sans-serif;color:var(--ink);font-size:14px;line-height:1.45;letter-spacing:normal}
main>.rfc{display:grid;gap:16px}.rfc *{box-sizing:border-box}.rfc svg{display:block}
.rfc h1,.rfc h2,.rfc p{margin:0}.rfc h1{font-size:18px;font-weight:600}.rfc h2{font-size:15px;font-weight:600}.rfc small{display:block;color:var(--mu);font-size:12px;font-weight:400}.rfc a{text-decoration:underline;cursor:pointer}
.ro-g{color:var(--mu);font-size:13px}
.ro-the{background:#fff;border-radius:12px;padding:18px;box-shadow:0 1px 3px rgba(0,0,0,.08);display:grid;gap:14px;min-width:0;align-content:start}
.ro-dau{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}.ro-dau p{color:var(--mu);font-size:13px;margin-top:2px}.ro-dau>div{min-width:0}
.ro-vun{display:flex;align-items:center;gap:8px;min-width:0}.ro-vun button{width:24px;height:24px;border:1px solid var(--li);border-radius:8px;background:#fff;line-height:1;flex:none}.ro-vun a{color:var(--mu);text-decoration:none;white-space:nowrap}.ro-vun em{color:var(--mu);font-style:normal}.ro-vun b{font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ro-toi{display:flex;align-items:center;gap:16px;background:#222326;color:#fff;border-radius:12px;padding:16px 18px;flex-wrap:wrap}.ro-toi .ro-dan{flex:1;min-width:200px}.ro-toi p,.ro-toi small{color:#c9cdd2;font-size:13px;overflow-wrap:anywhere}
.ro-ic{width:44px;height:44px;flex:none;border-radius:12px;background:var(--p);color:#15181b;display:grid;place-items:center}.ro-ic svg{width:24px;height:24px}
.ro-gl{display:flex;gap:8px;flex-wrap:wrap}
.ro-so{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.ro-so>div{background:#fff;border-radius:12px;padding:14px 18px;box-shadow:0 1px 3px rgba(0,0,0,.08);min-width:0}.ro-so span{color:var(--mu);font-size:13px}.ro-so b{display:block;font-size:24px;font-weight:700;line-height:1.3;font-variant-numeric:tabular-nums}
.ro-nut{display:flex;gap:8px;flex-wrap:wrap}.ro-nut>i{flex:1}.ro-nut.g{justify-content:center}
.ro-b{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:36px;padding:6px 14px;border:1px solid #cdd2d7;border-radius:10px;background:#fff;color:#15181b;font:500 14px Roboto,sans-serif;cursor:pointer;white-space:nowrap}.ro-b:hover{background:#f1eee9}.ro-b.p{background:var(--p);border-color:var(--p)}.ro-b.p:hover{background:#e0b400}.ro-b.d{background:#c4291c;border-color:#c4291c;color:#fff}.ro-b:disabled{opacity:.5;cursor:not-allowed}.ro-b.toi{background:#2b3137;border-color:#454c54;color:#fff}.ro-b.toi:hover{background:#39414a}.ro-b.r{border-style:dashed;width:100%}
.rfc button:focus-visible,.rfc input:focus-visible,.rfc select:focus-visible{outline:2px solid #f5c400;outline-offset:1px}
.ro-h{display:inline-block;flex:none;padding:3px 10px;border-radius:99px;background:#eceff2;color:#3c444c;font-size:12.5px;font-weight:500}.ro-h.x{background:#e3f4e8;color:#14532d}.ro-h.v{background:#fdf0cf;color:#6b4a00}.ro-h.c{background:#e4ecfb;color:#1e3a8a}
.ro-tab{display:flex;gap:4px;border-bottom:1px solid var(--li);overflow-x:auto}.ro-tab button{padding:8px 12px;border:0;background:none;color:var(--mu);font:500 14px Roboto,sans-serif;border-bottom:2px solid transparent;margin-bottom:-1px;white-space:nowrap;cursor:pointer}.ro-tab button.on{color:#15181b;border-color:#15181b}
.ro-cuon{overflow-x:auto}.ro-t{width:100%;border-collapse:collapse;font-size:14px}.ro-t th{text-align:left;font-weight:500;color:var(--mu);font-size:13px;padding:8px 10px;border-bottom:1px solid var(--li);white-space:nowrap}.ro-t td{padding:10px;border-bottom:1px solid #efece6;vertical-align:middle}.ro-t .n{text-align:right;font-variant-numeric:tabular-nums}.ro-t b{font-weight:600}.ro-t tfoot td{border-bottom:0;color:var(--mu);background:#faf9f6}.ro-t tfoot b{color:#15181b}.ro-bam{cursor:pointer}.ro-bam:hover{background:#faf9f6}
.ro-ls{list-style:none;margin:0;padding:0;display:grid;gap:12px}.ro-ls li{position:relative;padding-left:20px}.ro-ls li:before{content:"";position:absolute;left:3px;top:7px;width:8px;height:8px;border-radius:50%;background:#cdd2d7}.ro-ls li:first-child:before{background:var(--p)}
.ro-tien{height:8px;border-radius:9px;background:#eceff2;overflow:hidden}.ro-tien i{display:block;height:100%;background:#2e7d4f}
.ro-i{width:100%;min-width:0;height:36px;border:1px solid var(--li);border-radius:10px;background:#fff;padding:4px 12px;font:400 14px Roboto,sans-serif;color:#15181b}select.ro-i{appearance:none;padding-right:28px;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2359616a' stroke-width='2'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E") no-repeat right 8px center/16px;text-overflow:ellipsis}.ro-i:disabled{background:#f1eee9;color:var(--mu)}.ro-i.n{text-align:center;padding:4px 6px}
.ro-f{display:grid;gap:6px;font-size:14px}.ro-f>span:first-child{font-weight:500}.ro-f i{color:#c4291c;font-style:normal}
.ro-st{display:inline-flex;justify-self:start;border:1px solid #cdd2d7;border-radius:10px;overflow:hidden;background:#fff}.ro-st button{width:34px;height:34px;border:0;background:#f5f4f0;font-size:18px;line-height:1;cursor:pointer}.ro-st input{width:48px;border:0;text-align:center;font:500 14px Roboto,sans-serif;appearance:textfield;-moz-appearance:textfield;background:#fff}.ro-st input::-webkit-inner-spin-button{display:none}
.ro-x{width:34px;height:34px;border:0;background:none;color:var(--mu);font-size:20px;line-height:1;cursor:pointer;flex:none}.ro-x:hover{color:#15181b}
.ro-kieu{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:14px}.ro-kieu button{text-align:left;padding:12px 16px;border:1px solid var(--li);border-radius:12px;background:#fff;cursor:pointer;font:400 14px Roboto,sans-serif}.ro-kieu b{font-weight:600}.ro-kieu button.on{border-color:#15181b;box-shadow:inset 0 0 0 1px #15181b;background:#fffbea}
.ro-form{display:grid;gap:14px}.ro-2{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:14px;align-items:start}
.ro-bao{background:#fdf6e0;border-radius:12px;padding:14px 18px;display:grid;gap:10px}.ro-bao .ro-cuon{background:#fff;border-radius:10px}
.ro-sp{border:1px solid var(--li);border-radius:12px;padding:14px;display:grid;gap:8px}.ro-spd{display:flex;align-items:flex-end;gap:6px}.ro-spd .ro-f{flex:1;min-width:0}
.ro-pld{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin-top:6px}.ro-pld b{font-weight:500}
.ro-pl{display:grid;grid-template-columns:minmax(0,1.5fr) 72px 124px 116px 34px;gap:8px;align-items:start}.ro-plh{font-size:12px;color:var(--mu)}.ro-plm{grid-template-columns:minmax(0,1fr) 72px auto}.ro-ten small{margin:2px 0 0 2px}
.ro-cuoi{display:flex;justify-content:flex-end;align-items:center;gap:8px;flex-wrap:wrap}.ro-cuoi>span{color:var(--mu);font-size:13px}.ro-dinh{position:sticky;bottom:0;background:rgba(245,244,240,.96);padding:12px 0;z-index:20}
.ro-quet{display:flex;align-items:center;gap:12px;border:1px dashed #b9bec4;border-radius:12px;padding:10px 14px;flex-wrap:wrap}.ro-quet span{flex:1;min-width:160px}.ro-quet svg{width:22px;height:22px}.ro-quet.ok{border:1px solid #a7d7b6;background:#f0faf3;color:#14532d}
.ro-trong{display:grid;justify-items:center;gap:8px;border:1px dashed #cdd2d7;border-radius:12px;padding:20px 16px;text-align:center}.ro-trong>svg{width:26px;height:26px}.ro-tim{width:100%;max-width:420px}.ro-tim button{display:block;width:100%;text-align:left;padding:9px 12px;border:0;border-bottom:1px solid #efece6;background:#faf9f6;font:400 13px Roboto,sans-serif;cursor:pointer}
.ro-kh{border:1px solid var(--li);border-radius:12px;padding:14px;display:grid;gap:10px;background:#fff}
.ro-ot{display:flex;align-items:center;gap:10px;min-width:0;white-space:normal}.ro-ot .ro-ic{width:40px;height:40px}.ro-ot b{font-weight:600;font-size:14px}
.ro-hang{cursor:pointer;background:#fffdf5}.ro-mui{font-size:20px;color:var(--mu)}.ro-molong{position:sticky;left:0;padding:14px;display:grid;gap:12px;white-space:normal}.ro-mo>td{background:#fffdf5;padding:0}
.ro-dt summary{cursor:pointer;white-space:normal}.ro-dt .ro-ct{margin-top:8px;max-width:560px;background:#fff;border-radius:10px}.ro-dt .ro-ct td,.ro-dt .ro-ct th{padding:6px 10px}
.ro-dong{border:0;background:none;padding:4px 0;color:var(--mu);font:400 13px Roboto,sans-serif;cursor:pointer;text-align:left}.ro-dong:hover{color:#15181b}
.ro-nen{position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:150}.ro-hop{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:151;width:min(460px,calc(100vw - 24px));max-height:calc(100vh - 24px);overflow:auto;background:#fff;border-radius:14px;padding:20px;display:grid;gap:14px;box-shadow:0 20px 50px rgba(0,0,0,.25)}.ro-hai{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:767px){.ro-so{grid-template-columns:1fr 1fr;gap:10px}.ro-2{grid-template-columns:minmax(0,1fr)}.ro-the{padding:14px}.ro-nut:not(.g)>.ro-b{flex:1 1 40%}.ro-nut>i{display:none}
 .ro-kieu button{padding:10px 12px}.ro-plh{display:none}.ro-pl:not(.ro-plm){grid-template-columns:minmax(0,1fr) 108px 34px;border-bottom:1px solid #efece6;padding-bottom:10px}.ro-pl:not(.ro-plm)>:nth-child(1){grid-column:1}.ro-pl:not(.ro-plm)>:nth-child(2){grid-column:2}.ro-pl:not(.ro-plm)>:nth-child(5){grid-column:3;grid-row:1}.ro-pl:not(.ro-plm)>:nth-child(3){grid-column:1;grid-row:2}.ro-pl:not(.ro-plm)>:nth-child(4){grid-column:2/4;grid-row:2}
 .ro-t thead{display:none}.ro-t,.ro-t tbody,.ro-t tfoot{display:block}.ro-t tr{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;padding:10px 0;border-bottom:1px solid #efece6}.ro-t td{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:0;border:0;text-align:right}.ro-t td:first-child{grid-column:1/-1;display:block;text-align:left}.ro-t td[data-l]:not(:first-child):before{content:attr(data-l);color:var(--mu);font-size:12.5px;text-align:left}.ro-t td[data-l^="Hạn"],.ro-t td[data-l="Tình trạng"],.ro-t td[data-l="Đang ở"],.ro-t td[data-l="Rổ"],.ro-t td:has(.ro-st),.ro-t td:has(.ro-h){grid-column:1/-1}.ro-t tfoot tr{border:0;padding:8px}.ro-t tfoot td:not(:first-child){display:none}
 .ro-cuoi>span{width:100%}.ro-cuoi .ro-b{flex:1}.ro-toi{padding:14px}.ro-gl .ro-b{white-space:normal;text-align:left}}
`;document.head.append(st);
window.RO={sau,trang,menu,formRo,bangMon,roi,canh,nut,trangThai,ds:()=>S.ro,tong,ngoai,mon,dong:dongHop,tenMon,moi:()=>{F=null},mau:()=>{F=Object.assign(formMoi(),{epc:epcMoi()},MAU())}};
})();
