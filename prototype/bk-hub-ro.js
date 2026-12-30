/* Thẻ chung: 1 nhóm = 1 thẻ, trong nhóm có nhiều món quản lý theo số lượng.
   Thiết kế chốt 22/12/2026; hệ thống thật có từ 28/12/2026, vài chỗ trình bày khác. Dùng chung cho bk-hub.html và 2 màn điện thoại.
   Dữ liệu nằm ở localStorage "sfRo" (nút Đặt lại dữ liệu ở mục lục sẽ xoá). */
(()=>{
const KHOA='sfRo13',TT=['Nguyên seal','Đã dùng'];
// tình trạng khi nhận: 6 mục như form Gắn thẻ cũ, chọn được nhiều. Tồn kho vẫn đếm theo 2 nhóm TT: còn seal (Còn nguyên, Móp / xước vỏ hộp) và đã dùng (các mục còn lại)
const TC=['Còn nguyên','Đã mở seal','Đã dùng thử','Móp / xước vỏ hộp','Thiếu phụ kiện','Hư hỏng'];
const nhomTT=l=>l.every(x=>x===TC[0]||x===TC[3])?TT[0]:TT[1],hienTT=x=>x.tc||x.tt;
// khi chọn món để xuất: mỗi tình trạng (kèm ghi chú) là một dòng riêng, để lấy đúng món
const tenTT=x=>x.tc&&x.tc!==TC[0]?x.tc:x.tt,kTT=x=>(tenTT(x)+(x.gc?': '+x.gc:'')).replace(/\|/g,'/'),khop=y=>x=>x.it===y.it&&(y.k?kTT(x)===y.k:x.tt===y.tt),chuTT=y=>(y.k||y.tt).toLowerCase();
const SP=[['SP-0301','Son dưỡng Dove (hàng mẫu)','Dove'],['SP-0302','Mi giả tự nhiên (hàng mẫu)','Mây Atelier'],['SP-0303','Bút chì kẻ mày (hàng mẫu)','Clio'],['SP-0304','Dây buộc tóc (hàng mẫu)','An Nhiên Home']];
const KV=['Tòa chính · Kho tầng 6 · Kho Lucky','Tòa chính · Kho tầng 6 · Kho Min','Tòa chính · Tầng G · Kho Mit'];
const STU=['Stu 1','Stu 2','Stu 3'];
const LOAI={studio:['Xuất studio','XS','studio-checkouts'],muon:['Khoản mượn','KM','loans'],vc:['Vận chuyển','PX','shipments']};
const dsSP=()=>[...SP,...(S.sp||[])];
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const t=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const chu=e=>(e?.textContent||'').trim().replace(/\s+/g,' ');
const bo=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d');
const MAXA=12;                        // số ảnh tối đa của một sản phẩm con
const so=n=>String(n).padStart(2,'0');
const gio=()=>{const d=new Date();return`${so(d.getHours())}:${so(d.getMinutes())} ${d.getDate()} thg ${d.getMonth()+1}`};
const homnay=()=>{const d=new Date();return`${so(d.getDate())}/${so(d.getMonth()+1)}/${d.getFullYear()}`};
const MO='Ngày mở bao bì / bóc seal';
const dmy=s=>{const m=/^(\d\d)\/(\d\d)\/(\d{4})$/.exec(s||'');if(!m)return null;const d=new Date(+m[3],m[2]-1,+m[1]);return d.getDate()===+m[1]&&d.getMonth()===m[2]-1?d:null};
const vn=d=>`${so(d.getDate())}/${so(d.getMonth()+1)}/${d.getFullYear()}`;
// hàng đã mở: hạn sau mở = ngày mở + PAO; dùng được đến = ngày nào tới trước giữa HSD và hạn sau mở
const hanMo=x=>{const d=dmy(x.mo),n=+x.pao;if(!d||!n)return null;if(x.dv==='ngày')return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n);const m=d.getMonth()+n*(x.dv==='năm'?12:1);return new Date(d.getFullYear(),m,Math.min(d.getDate(),new Date(d.getFullYear(),m+1,0).getDate()))};
const hanDung=x=>{const a=dmy(x.hsd),b=hanMo(x);return a&&b?(b<a?b:a):a||b};
const hanChu=x=>{const d=hanDung(x);return d?vn(d):x.hsd||''};
const thuTu=x=>{const d=hanDung(x);return d?+d:9e15};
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
const luu=()=>{try{localStorage.setItem(KHOA,JSON.stringify(S))}catch(e){try{localStorage.setItem(KHOA,JSON.stringify(S,(k,v)=>k==='anh'?undefined:v))}catch(_){}}};
const them=(ds,p)=>{if(p.q<1)return;const c=ds.find(x=>['it','d','hsd','tt','noi','gc','mo','pao','dv','tc'].every(k=>(x[k]||'')===(p[k]||'')));c?c.q+=p.q:ds.push({...p})};
// lấy q món khớp điều kiện, đợt hết hạn sớm nhất ra trước; trả về các phần đã lấy
// món đã có phiếu vận chuyển đang chuẩn bị: còn nằm trong kho nhưng không lấy được nữa
const CHO='Chờ xuất kho';
const lay=(ds,dk,q)=>{const ra=[];for(const x of ds.filter(x=>dk(x)&&x.nhan!==CHO).sort((a,b)=>thuTu(a)-thuTu(b))){if(q<1)break;const n=Math.min(q,x.q);x.q-=n;q-=n;ra.push({...x,q:n})}for(let i=ds.length;i--;)if(ds[i].q<1)ds.splice(i,1);return ra};
const tong=(ds,dk=()=>1)=>ds.filter(dk).reduce((a,x)=>a+x.q,0);
const ma=(sp,n)=>{const d=S.ma[sp]??=[];let i=d.findIndex(x=>bo(x)===bo(n));if(i<0)i=d.push(n)-1;return sp+'-'+so(i+1)};
const roi=id=>S.ro.find(r=>r.id===id||r.epc===id);
const phieuCua=r=>S.px.filter(p=>p.ro===r.id);
const ngoai=(r,it)=>phieuCua(r).flatMap(p=>p.con).filter(x=>!it||x.it===it);
const mon=r=>{const m={};[...r.kho,...ngoai(r)].forEach(x=>m[x.it]=1);Object.keys(r.ten2).forEach(k=>m[k]=1);return Object.keys(m).sort()};
// món không còn trong kho, kèm nhãn trạng thái như hệ thống
const THUNHAN=['Trong kho',CHO,'Đang vận chuyển','Tại studio','Đang live','Đang cho mượn','Thất lạc','Đã tiêu hủy','Đã rời kho','Đã rời kho · Trả brand','Đã rời kho · Tặng / tiêu hao','Đã rời kho · Thanh lý'];
const xepNhan=o=>Object.entries(o).sort((a,b)=>THUNHAN.indexOf(a[0])-THUNHAN.indexOf(b[0]));
const roiKho=(r,ds,nhan)=>(r.roi??=[]).push(...ds.map(x=>({...x,nhan})));
const nhanRoi=l=>'Đã rời kho'+(/^(Trả brand|Tặng|Thanh lý)/.test(l)?' · '+l:'');
const ngoaiNhan=(r,it)=>[...phieuCua(r).flatMap(p=>p.con.map(x=>({...x,nhan:x.nhan||{studio:'Tại studio',muon:'Đang cho mượn',vc:'Đang vận chuyển'}[p.l]}))),...(r.roi||[])].filter(x=>!it||x.it===it);
const gomNoi=ds=>{const o={};ds.forEach(x=>o[x.noi]=(o[x.noi]||0)+x.q);return Object.entries(o).map(([k,v])=>`${k}: ${v}`).join(' · ')};
const ghi=(o,v,x)=>o.ls.unshift({t:gio(),m:Date.now(),ai:toi(),v,...(x?{...x,ct:x.ct.map(({it,tt,q,gc,tc})=>({it,tt,q,gc,tc})),sau:tong(o.kho)}:{})});
const ghiP=(p,viec,v)=>{ghi(p,v);p.ls[0].viec=viec};
const KHO='Kho Lucky',NGOAI='Ngoài kho';
// tất cả dòng có chi tiết món, mới nhất trước; dau: + vào kho, − ra kho, 0 không đổi tồn
const nhatKy=()=>S.ro.flatMap(r=>r.ls.filter(x=>x.ct).map(x=>({r,x,n:tong(x.ct),dau:x.den===KHO?1:x.tu===KHO?-1:0}))).sort((a,b)=>b.x.m-a.x.m);
const tenMon=(r,it)=>r.ten2[it].n,tenSP=c=>(dsSP().find(x=>x[0]===c)||['','',''])[1],hieu=c=>(dsSP().find(x=>x[0]===c)||['','',''])[2];

function moiRo(f){const r={id:'RFID-'+String(S.ro.length+1).padStart(3,'0'),epc:f.epc,ten:f.ten,nh:f.nh||{},kv:f.kv,kho:[],ten2:{},ls:[],mat:0,huy:0,vao:0,ra:0,ve:0};S.ro.push(r);return r}
function nhapRo(r,f){let n=0;const ct=[];f.sp.forEach(s=>s.pl.forEach(x=>{const it=ma(s.sp,x.n);r.ten2[it]={n:x.n,sp:s.sp,anh:[...(r.ten2[it]?.anh||[]),...(x.anh||[])].slice(0,MAXA)};them(r.kho,{it,d:f.ngay,hsd:x.hsd,tt:x.tt,q:x.q,gc:x.gc||'',mo:x.mo||'',pao:x.pao||'',dv:x.dv||'',tc:x.tc||''});ct.push({it,tt:x.tt,q:x.q,gc:x.gc||'',tc:x.tc||''});n+=x.q}));r.vao+=n;
 ghi(r,`Nhập kho ${n} món (đợt ${f.ngay}): `+f.sp.flatMap(s=>s.pl.map(x=>`${x.q} ${x.n} ${hienTT(x).toLowerCase()}${x.gc?` (${x.gc})`:''}`)).join(', '),{nv:'Nhập mới',tu:NGOAI,den:KHO,ct});return n}
function taoPhieu(l,r,dong,o){const p={id:LOAI[l][1]+'-'+(401+S.px.length),l,ro:r.id,noi:o.noi,han:o.han||'',gc:o.gc||'',t:gio(),ai:toi(),yc:dong,con:[],xuat:{},tra:{},ls:[],cho:l==='muon',loai:o.loai||'',sdt:o.sdt||''};
 S.px.unshift(p);if(l!=='studio')ghiP(p,l==='muon'?'Yêu cầu mượn':'Tạo phiếu','');if(!p.cho)giao(p);return p}
function giao(p){const r=roi(p.ro);p.cho=false;const ten=[];p.yc.forEach(y=>{lay(r.kho,khop(y),y.q).forEach(x=>{them(p.con,{...x,noi:p.noi});p.xuat[y.it]=(p.xuat[y.it]||0)+x.q});ten.push(`${y.q} ${tenMon(r,y.it)} ${chuTT(y)}`)});
 const n=tong(p.yc);r.ra+=n;ghi(r,`${LOAI[p.l][0]} ${p.id}: ${ten.join(', ')} → ${p.noi}`,{nv:LOAI[p.l][0],tu:KHO,den:p.noi,ct:p.yc});ghiP(p,{studio:'Mang ra studio',muon:'Đã giao',vc:'Giao cho vận chuyển'}[p.l],ten.join(', ')+(p.gc?' · '+p.gc:''))}
function chuyen(p,it,tu,tt,q,den,tt2,gc){const r=roi(p.ro);lay(p.con,x=>x.it===it&&x.noi===tu&&x.tt===tt,q).forEach(x=>them(p.con,{...x,noi:den,tt:tt2,tc:tt2===x.tt?x.tc:TC[2],gc:gc||x.gc||''}));
 const v=`Chuyển ${q} ${tenMon(r,it)} từ ${tu} sang ${den}`+(tt2!==tt?`, đổi sang ${tt2.toLowerCase()}`:'')+(gc?` · ${gc}`:'');ghiP(p,'Sửa vị trí',v);ghi(r,`${p.id}: ${v}`,{nv:'Chuyển studio',tu,den,ct:[{it,tt:tt2,q}]})}
function nhanVe(p,ds,gc,mo,pao,dv){const r=roi(p.ro),ct=[],tuDau=new Set();let n=0;const ten=[];ds.forEach(({it,noi,a,b})=>{
  const vao=(l,tt)=>l.forEach(x=>{const{noi:_,nhan:_n,...y}=x;them(r.kho,{...y,tt,gc:tt===TT[1]&&gc?gc:y.gc||'',...(tt===TT[1]&&x.tt===TT[0]?{tc:TC[2],mo:mo||'',...(pao?{pao,dv}:{})}:{})});p.tra[it]=(p.tra[it]||0)+x.q;n+=x.q});
  // hàng đã dùng lấy từ phần đã dùng trước, còn thiếu thì lấy từ phần nguyên seal (vừa bị mở ở ngoài)
  vao(lay(p.con,x=>x.it===it&&x.noi===noi&&x.tt===TT[0],a),TT[0]);
  const c=Math.min(b,tong(p.con,x=>x.it===it&&x.noi===noi&&x.tt===TT[1]));vao(lay(p.con,x=>x.it===it&&x.noi===noi&&x.tt===TT[1],c),TT[1]);vao(lay(p.con,x=>x.it===it&&x.noi===noi,b-c),TT[1]);
  if(a)ten.push(`${a} ${tenMon(r,it)} nguyên seal`);if(b)ten.push(`${b} ${tenMon(r,it)} đã dùng`);tuDau.add(noi);if(a)ct.push({it,tt:TT[0],q:a});if(b)ct.push({it,tt:TT[1],q:b})});
 r.ve+=n;const v=`Nhập lại kho ${n} món: ${ten.join(', ')}`+(gc?` · ${gc}`:'');ghiP(p,p.l==='studio'?'Mang về':'Đã trả',ten.join(', ')+(gc?' · '+gc:''));ghi(r,`${p.id}: ${v}`,{nv:'Nhập lại kho',tu:[...tuDau].join(', '),den:KHO,ct});return n}

/* cảnh dựng sẵn theo ví dụ nhóm son: nhap → xuat → chuyen → tra */
function canh(c){S={ma:{},ro:[],px:[]};const f={epc:'E2003412000000000000B001',ten:SP[0][1],nh:{muc:['Event']},kv:KV[0],ngay:homnay(),sp:[{sp:'SP-0301',pl:c==='tinhtrang'?[['Son hồng',5],['Son hồng',2,TC[3],'Móp góc hộp'],['Son hồng',1,TC[1],'Mở để chụp ảnh'],['Son hồng',2,TC[2],'Đã thử màu'],['Son đỏ',3],['Son đỏ',1,TC[2]+', '+TC[4],'Mất nắp'],['Son cam',2],['Son cam',1,TC[5],'Gãy thân son']].map(([n,q,tc,gc])=>({n,q,tt:tc?nhomTT(tc.split(', ')):TT[0],hsd:'31/12/2027',...(tc?{tc,gc}:{}),...(tc&&tc!==TC[3]?{mo:'01/12/2026',pao:6,dv:'tháng'}:{})})):c==='ngoai'?[['Son hồng',2],['Son hồng',2,'30/06/2027'],['Son hồng',1,0,'Móp góc hộp',TC[3]],['Son hồng',2,0,'Đã thử màu',TC[2]],['Son hồng',1,0,'Mở để chụp ảnh',TC[1]],['Son đỏ',3],['Son đỏ',1,0,'Xước nắp hộp',TC[3]],['Son đỏ',1,0,'Đã quay review',TC[2]],['Son cam',3]].map(([n,q,h,gc,tc])=>({n,q,tt:tc?nhomTT([tc]):TT[0],hsd:h||'31/12/2027',...(tc?{gc,tc}:{}),...(tc&&tc!==TC[3]?{mo:'01/12/2026',pao:6,dv:'tháng'}:{})})):(c==='nhan'?[['Son hồng',7],['Son đỏ',3],['Son cam',3]]:[['Son hồng',5],['Son đỏ',3],['Son cam',2]]).map(([n,q])=>({n,q,tt:TT[0],hsd:'31/12/2027'}))}]};
 const r=moiRo(f);nhapRo(r,f);const b=['nhap','xuat','chuyen','tra'].indexOf(c);
 if(b>0){const p=taoPhieu('studio',r,[{it:'SP-0301-02',tt:TT[0],q:2}],{noi:'Stu 2',gc:'Phục vụ Live'});
  if(b>1)chuyen(p,'SP-0301-02','Stu 2',TT[0],1,'Stu 3',TT[0],'');
  if(b>2)nhanVe(p,[{it:'SP-0301-02',noi:'Stu 2',a:1,b:0},{it:'SP-0301-02',noi:'Stu 3',a:0,b:1}],'')}
 if(c==='ngoai'){const x=(it,q,d)=>({it,tt:TT[d?1:0],q}),H='SP-0301-01',D='SP-0301-02',C='SP-0301-03';
  taoPhieu('studio',r,[x(H,1),x(H,1,1)],{noi:'Stu 2',gc:'Phục vụ Live'});giao(taoPhieu('muon',r,[x(H,1)],{noi:'Người mượn A',gc:'Quay review'}));taoPhieu('vc',r,[x(D,1)],{noi:'Kho brand Dove',gc:'Trả brand'});
  const di=(y,nhan,nv,v)=>{roiKho(r,lay(r.kho,z=>z.it===y.it&&z.tt===y.tt,y.q),nhan);ghi(r,`${v} ${y.q} món: ${tenMon(r,y.it)} ${y.tt.toLowerCase()}`,{nv,tu:KHO,den:NGOAI,ct:[y]})};
  di(x(D,1,1),nhanRoi('Tặng / tiêu hao'),'Xuất kho','Xuất hẳn (Tặng / tiêu hao)');r.ra+=1;di(x(C,1),'Thất lạc','Thất lạc','Báo thất lạc');r.mat+=1}
 if(c==='nhan'){const x=(it,q)=>[{it,tt:TT[0],q}];const st=taoPhieu('studio',r,x('SP-0301-01',2),{noi:'Stu 2',gc:'Phục vụ Live'});st.con[0].q=1;st.con.push({...st.con[0],nhan:'Đang live'});giao(taoPhieu('muon',r,x('SP-0301-01',1),{noi:'Người mượn A',gc:'Quay review'}));taoPhieu('vc',r,x('SP-0301-01',1),{noi:'Kho brand Dove',gc:'Trả brand'});
  {const[l]=lay(r.kho,y=>y.it==='SP-0301-01',1);r.kho.push({...l,nhan:CHO});const p={id:'PX-404',l:'vc',ro:r.id,noi:'Kho brand Dove',han:'',gc:'Trả brand',t:gio(),ai:toi(),yc:x('SP-0301-01',1),con:[],xuat:{},tra:{},ls:[],cho:false,cbi:true};S.px.unshift(p);ghiP(p,'Tạo phiếu','')}
  [['mat','Thất lạc','Báo thất lạc'],['huy','Tiêu hủy','Tiêu hủy']].forEach(([k,nv,v])=>{const ct=x('SP-0301-02',1);roiKho(r,lay(r.kho,y=>y.it==='SP-0301-02',1),k==='mat'?'Thất lạc':'Đã tiêu hủy');r[k]+=1;ghi(r,`${v} 1 món: Son đỏ nguyên seal`,{nv,tu:KHO,den:NGOAI,ct})});
  ['Trả brand','Xuất kho (lý do khác)','Tặng / tiêu hao','Thanh lý'].forEach((l,i)=>{const it=i?'SP-0301-03':'SP-0301-02',ct=x(it,1);roiKho(r,lay(r.kho,y=>y.it===it,1),nhanRoi(l));r.ra+=1;ghi(r,`Xuất hẳn (${l}): 1 ${tenMon(r,it)} nguyên seal → Ngoài kho`,{nv:'Xuất kho',tu:KHO,den:NGOAI,ct})})}
 luu()}
try{S=JSON.parse(localStorage.getItem(KHOA))}catch(e){}
if(!S||!S.ro)canh('ngoai');

/* ---------- mảnh giao diện ---------- */
const nut=(v,ten,k='',o='')=>/^moxuat/.test(v)&&!tao(v.split('|')[1])?'':`<button type="button" class="ro-b ${k}" data-ro="${t(v)}" ${o}>${ten}</button>`;
const huy=(x,k='')=>`<span class="ro-h ${k}">${t(x)}</span>`;
const chon=(id,ds,v,ph)=>`<select class="ro-i" data-ri="${id}">${ph?`<option value="">${ph}</option>`:''}${ds.map(d=>{const[a,b]=Array.isArray(d)?d:[d,d];return`<option value="${t(a)}"${a===v?' selected':''}>${t(b)}</option>`}).join('')}</select>`;
const o1=(id,v,ph='',x='')=>`<input class="ro-i" data-ri="${id}" value="${t(v)}" placeholder="${t(ph)}" ${x}>`;
const f1=(ten,h,bb)=>`<label class="ro-f"><span>${ten}${bb?' <i>*</i>':''}</span>${h}</label>`;
let Q={},sauDem=()=>{};
const dem=(k,max,v=0)=>{Q[k]=Math.min(Q[k]??v,max);return`<span class="ro-st"><button type="button" data-ro="buoc|${t(k)}|-1" aria-label="Bớt 1">−</button><input type="number" min="0" max="${max}" data-rq="${t(k)}" value="${Q[k]}" aria-label="Số lượng"><button type="button" data-ro="buoc|${t(k)}|1" aria-label="Thêm 1">+</button></span>`};
const SONG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="1.6"/><path d="M8.5 8.5a5 5 0 0 0 0 7M15.5 8.5a5 5 0 0 1 0 7M5.6 5.6a9 9 0 0 0 0 12.8M18.4 5.6a9 9 0 0 1 0 12.8"/></svg>';
const RO_SVG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 4.3v9.4L12 21l-8-4.3V7.3zM4 7.3l8 4.4 8-4.4M12 11.7V21M8 5.2l8 4.3"/></svg>';
// 3 nút chọn cách gán thẻ, web và máy quét dùng chung; gan(khoá, tham số, thứ tự) trả về thuộc tính bấm của từng nút
const KIEU=[['rieng','','Thẻ riêng','1 sản phẩm / 1 thẻ','<rect x="3.5" y="6" width="17" height="12" rx="2"/><path d="M7.5 9.5v5M10.5 9.5v5M13.5 9.5v5M16.5 9.5v5"/>'],['chung','1','Thẻ chung','1 nhóm / 1 thẻ','<path d="M12 3l8 4.3v9.4L12 21l-8-4.3V7.3zM4 7.3l8 4.4 8-4.4M12 11.7V21"/>'],['khongthe','khong','Không thẻ','Nhập thủ công','<rect x="5" y="4.5" width="14" height="16" rx="2"/><path d="M9 3h6v3.5H9zM9 11h6M9 15h6"/>']];
const hinhKieu=k=>KIEU.find(x=>x[0]===k)[4];
const nutKieu=(k,gan)=>KIEU.map(([m,a,ten,g,ic],i)=>`<button type="button" role="radio" aria-checked="${k===m}" ${gan(m,a,i)} class="${k===m?'on':''}"><span class="ki"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ic}</svg></span><span class="kt"><b>${ten}</b><small>${g}</small></span><span class="kr"></span></button>`).join('');
const vun=(a,b)=>`<div class="ro-vun"><button type="button" data-ro="di|${a[0]}" aria-label="Quay lại">‹</button><a data-ro="di|${a[0]}">${a[1]}</a><em>›</em><b>${t(b)}</b></div>`;
const bangCt=(r,x,gon)=>gon?x.ct.map(c=>`${t(tenMon(r,c.it))} · ${hienTT(c)} × ${c.q}${c.gc?` (${t(c.gc)})`:''}`).join('<br>'):`<table class="ro-t ro-ct"><thead><tr><th>Mã món con</th><th>Phân loại</th><th>Tình trạng</th><th class="n">Số lượng</th></tr></thead><tbody>${x.ct.map(c=>`<tr><td>${c.it}</td><td><b>${t(tenMon(r,c.it))}</b></td><td>${hienTT(c)}${c.gc?`<small>${t(c.gc)}</small>`:''}</td><td class="n">${c.q}</td></tr>`).join('')}</tbody></table>`;
const lichSu=ls=>`<ol class="ro-ls">${ls.map(x=>`<li>${t(x.v)}<small>${x.t} · ${t(x.ai)}</small></li>`).join('')}</ol>`;

// ảnh sản phẩm con
const veAnh=(l,ten,xoa)=>l.map((a,i)=>`<span class="anh1"><button type="button" data-xem aria-label="Xem ảnh ${i+1}${ten?' của '+t(ten):''}"><img src="${t(a)}" alt=""></button>${xoa?`<button type="button" class="anh-x" data-m="xoaanh" data-k="${i}" aria-label="Bỏ ảnh ${i+1}">×</button>`:''}</span>`).join('');
const thuNho=f=>new Promise(r=>{const u=URL.createObjectURL(f),i=new Image();i.onload=()=>{const k=Math.min(1,480/Math.max(i.width,i.height)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(i.width*k));c.height=Math.max(1,Math.round(i.height*k));const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(i,0,0,c.width,c.height);URL.revokeObjectURL(u);r(c.toDataURL('image/jpeg',.75))};i.onerror=()=>{URL.revokeObjectURL(u);r(null)};i.src=u});
document.addEventListener('click',e=>{const b=e.target.closest?.('[data-xem]'),c=$('.anh-to');if(c){c.remove();e.preventDefault();e.stopImmediatePropagation();return}if(!b)return;e.preventDefault();e.stopImmediatePropagation();const d=document.createElement('div');d.className='anh-to';d.setAttribute('role','dialog');d.setAttribute('aria-label','Xem ảnh, bấm để đóng');d.append($('img',b).cloneNode());document.body.append(d)},true);
document.addEventListener('keydown',e=>{const c=$('.anh-to');if(c&&e.key==='Escape'){c.remove();e.stopImmediatePropagation()}},true);
// bảng món con của một nhóm: dùng ở chi tiết nhóm, tra cứu, dòng mở rộng của Đơn vị, màn điện thoại
function bangMon(r,gon){const ds=mon(r);return`<div class="ro-cuon"><table class="ro-t"><thead><tr><th>Món con</th>${gon?'':'<th>Hạn gần nhất</th>'}<th class="n">Nguyên seal</th><th class="n">Đã dùng</th><th class="n">Trong kho</th><th>Ngoài kho</th></tr></thead><tbody>${ds.map(it=>{const k=r.kho.filter(x=>x.it===it),n=ngoaiNhan(r,it),h=[...k].sort((a,b)=>thuTu(a)-thuTu(b))[0];
 return`<tr><td data-l="Món con"><b>${t(tenMon(r,it))}</b><small>${it}</small>${k.filter(x=>x.gc||hienTT(x)!==TC[0]&&x.tc).map(x=>`<small class="ro-gcm">${x.q} ${hienTT(x).toLowerCase()}${x.gc?': '+t(x.gc):''}${hanMo(x)?` · hạn sau mở ${hanChu(x)}`:''}</small>`).join('')}${r.ten2[it]?.anh?.length?`<span class="anh-hg">${veAnh(r.ten2[it].anh,tenMon(r,it))}</span>`:''}</td>${gon?'':`<td data-l="Hạn gần nhất">${h&&hanChu(h)||'–'}</td>`}<td class="n" data-l="Nguyên seal">${tong(k,x=>x.tt===TT[0])}</td><td class="n" data-l="Đã dùng">${tong(k,x=>x.tt===TT[1])}</td><td class="n" data-l="Trong kho"><div><b>${tong(k)}</b>${tong(k,x=>x.nhan===CHO)?`<div class="ro-nhan ro-cx">${capNhan(CHO,tong(k,x=>x.nhan===CHO))}</div>`:''}</div></td><td data-l="Ngoài kho">${oNgoai(n)}</td></tr>`}).join('')}</tbody>
 <tfoot><tr><td>Cộng ${ds.length} món con</td>${gon?'':'<td></td>'}<td class="n">${tong(r.kho,x=>x.tt===TT[0])}</td><td class="n">${tong(r.kho,x=>x.tt===TT[1])}</td><td class="n"><b>${tong(r.kho)}</b></td><td>${tong(ngoaiNhan(r))} món</td></tr></tfoot></table></div>`}
const trangThai=r=>ttNhom(r);
function tabLoc(V,tb,nC,that,dang){const ch=nC.cloneNode(true);ch.removeAttribute('data-k');ch.dataset.ro='locchung';ch.firstChild.textContent='Thẻ chung';$('span',ch).textContent=S.ro.length;nC.firstChild.textContent='Thẻ riêng';nC.after(ch);nC.parentElement.classList.add('ro-loc');
 const goc1=that.find(dang),MO_=['bg-foreground','text-background','hover:bg-foreground/90'],TAT=['hover:bg-accent','hover:text-accent-foreground','dark:hover:bg-accent/50'];
 const chan=$$('*',V).find(e=>!e.children.length&&/^Trang \d+\/\d+ · tổng \d+$/.test(chu(e))),chanGoc=chan&&chan.textContent,tongGoc=chan?+chanGoc.match(/tổng (\d+)/)[1]:0;
 const ve=()=>{const c=tabLoc.chung,nay=c?ch:goc1;[...that,ch].forEach(e=>{if(!e)return;const b=e===nay;e.setAttribute('aria-pressed',b);e.classList.remove(...(b?TAT:MO_));e.classList.add(...(b?MO_:TAT))});
  [...tb.tBodies[0].rows].forEach(x=>{const n=x.classList.contains('ro-hang');x.style.display=(c?n:!n||goc1===that[0])?'':'none'});
  if(chan)chan.textContent=c?`Trang 1/1 · tổng ${S.ro.length}`:chanGoc.replace(/tổng \d+/,'tổng '+(tongGoc-(goc1===that[0]?0:S.ro.length)))};
 that.forEach(e=>e&&e.addEventListener('click',v=>{const cu=tabLoc.chung;tabLoc.chung=false;if(e===goc1){v.preventDefault();v.stopPropagation();if(cu)ve()}},true));
 tabLoc.ve=ve;ve()}
const oNgoai=ds=>{const o={};ds.forEach(x=>(o[x.nhan]??=[]).push(x));const d=xepNhan(o);return d.length?`<div class="ro-nhan">${d.map(([k,v])=>{const n=v.filter(x=>x.noi);return capNhan(k,tong(v),n.length?new Set(n.map(x=>x.noi)).size>1?gomNoi(n):n[0].noi:'')}).join('')}</div>`:'–'};

/* ---------- dòng nhóm ở danh sách Đơn vị và trang chi tiết: dùng đúng kiểu của hệ thống ---------- */
const NHOM='<span class="shrink-0 rounded-sm bg-primary px-1.5 text-micro font-bold text-primary-foreground">NHÓM</span>';
const ANH0='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="size-6 text-muted-foreground" aria-hidden="true"><path d="m2.25 15.75 5.159-5.159a2.25 2.25 0 0 1 3.182 0l5.159 5.159m-1.5-1.5 1.409-1.409a2.25 2.25 0 0 1 3.182 0l2.909 2.909m-18 3.75h16.5a1.5 1.5 0 0 0 1.5-1.5V6a1.5 1.5 0 0 0-1.5-1.5H3.75A1.5 1.5 0 0 0 2.25 6v12a1.5 1.5 0 0 0 1.5 1.5Z"/></svg>';
const anhDau=r=>mon(r).flatMap(i=>r.ten2[i].anh||[])[0];
const GACH='<span class="text-subtle">–</span>';
const vien=(x,k)=>`<span class="inline-flex items-center gap-1.5 rounded-pill px-2.5 py-0.5 text-caption font-medium ${k}"><span class="size-1.5 rounded-pill bg-current" aria-hidden="true"></span>${x}</span>`;
// nhãn của nhóm: đủ mọi trạng thái mà các món bên trong đang có, tên và màu như hệ thống; có từ 2 nhãn thì kèm số món
function nhanNhom(r){const o={};[...r.kho.map(x=>({q:x.q,nhan:x.nhan||'Trong kho'})),...ngoaiNhan(r)].forEach(x=>o[x.nhan]=(o[x.nhan]||0)+x.q);return xepNhan(o)}
const mauNhan=x=>x==='Trong kho'?'bg-success/15 text-success':/^(Tại|Đang|Chờ)/.test(x)?'bg-warn/15 text-warn':'bg-danger/10 text-danger';
const capNhan=(x,q,noi)=>`${vien(t(x),mauNhan(x)+' whitespace-nowrap')}<b>${q}</b>${noi?`<small>${t(noi)}</small>`:''}`;
const ttNhom=r=>{const d=nhanNhom(r);return d.length>1?`<span class="ro-nhan${d.length>4?' ro-doi':''}">${d.map(([x,q])=>capNhan(x,q)).join('')}</span>`:d.length?vien(t(d[0][0]),mauNhan(d[0][0])+' whitespace-nowrap'):vien('Nhóm trống','bg-muted text-muted-foreground')};
const nhan1=x=>`<span class="inline-flex items-center rounded-pill px-2 py-0.5 text-caption font-medium bg-muted text-foreground">${t(x)}</span>`;
const nhanMuc=r=>r.nh?.muc?.length?`<span class="inline-flex flex-wrap items-center gap-1">${r.nh.muc.map(nhan1).join('')}</span>`:GACH;
const hanNhom=r=>{const h=[...r.kho,...ngoai(r)].sort((a,b)=>thuTu(a)-thuTu(b))[0];return h&&hanChu(h)||''};
// mã BK của nhóm: dãy dài như hệ thống; số ở đây là mẫu, tính từ mã thẻ nên luôn giống nhau
const maBK=r=>{let h=2166136261,o='';for(let i=0;o.length<32;i++){for(const c of r.epc+i)h=Math.imul(h^c.charCodeAt(0),16777619)>>>0;o+=h.toString(16).padStart(8,'0')}return[o.slice(0,8),o.slice(8,12),'4'+o.slice(13,16),'a'+o.slice(17,20),o.slice(20)].join('-')};
const oNhom=r=>`<div class="flex items-center gap-3 whitespace-normal"><div class="flex size-10 shrink-0 sm:size-15 items-center justify-center overflow-hidden rounded-control bg-muted">${anhDau(r)?`<img src="${t(anhDau(r))}" alt="" class="size-full object-cover">`:ANH0}</div><div class="grid min-w-0 gap-1"><div class="line-clamp-2 text-body font-semibold leading-snug [overflow-wrap:anywhere]">${t(r.ten)}</div><div class="flex min-w-0 items-center gap-1.5 text-small">${NHOM}<span class="truncate font-mono tabular-nums">${r.epc}</span></div><span class="truncate font-mono text-micro tabular-nums text-muted-foreground" title="${maBK(r)}">${maBK(r)}</span></div></div>`;
// các dòng của hệ thống có cùng tên sản phẩm; mỗi dòng là {tên cột: nội dung ô}
function dongCung(tb,ten){if(!tb)return[];const th=[...tb.tHead.rows[0].cells].map(chu);
 return[...tb.tBodies[0].rows].filter(x=>!x.matches('.ro-hang')&&x.cells.length===th.length&&chu(x.cells[1].querySelector('.font-semibold'))===ten).map(x=>Object.fromEntries(th.map((h,i)=>[h,x.cells[i].innerHTML]).reverse()))}
const bangDV=()=>{const d=document.createElement('div'),x=R.trang[goc()+dsDonVi()];if(x)d.innerHTML=doc(x.m);return $('table',d)};

/* ---------- trang chi tiết nhóm: theo trang chi tiết đơn vị của hệ thống, thêm khối Sản phẩm con ---------- */
let tab='mon',mtab='con';const laMay=()=>document.body.classList.contains('may')||/[?&]may=1/.test(location.hash);
function trangRo(r){const V=vung(),n=ngoaiNhan(r),px=phieuCua(r),cuoi=tab==='ls';if(tab!=='dot')tab='mon';
 const dot=[...r.kho,...n].reduce((o,x)=>{const k=[x.d,x.it,x.hsd,x.tt,x.mo,x.pao,x.dv,x.tc].join('|');(o[k]??={...x,k:0,n:0})[x.nhan?'n':'k']+=x.q;return o},{});
 const than={mon:()=>bangMon(r),
  dot:()=>`<div class="ro-cuon"><table class="ro-t"><thead><tr><th>Món con</th><th>Ngày nhập</th><th>Tình trạng</th><th>Hạn sử dụng</th><th>Hạn sau mở</th><th class="n">Trong kho</th><th class="n">Ngoài kho</th></tr></thead><tbody>${Object.values(dot).sort((a,b)=>thuTu(a)-thuTu(b)).map(x=>`<tr><td data-l="Món con"><b>${t(tenMon(r,x.it))}</b><small>${x.it}</small></td><td data-l="Ngày nhập">${x.d}</td><td data-l="Tình trạng"><span>${hienTT(x)}${x.mo?`<small>mở ${x.mo}${x.pao?` · ${x.pao} ${x.dv}`:''}</small>`:''}</span></td><td data-l="Hạn sử dụng">${x.hsd||'–'}</td><td data-l="Hạn sau mở">${hanMo(x)?`<b>${hanChu(x)}</b>`:'–'}</td><td class="n" data-l="Trong kho">${x.k}</td><td class="n" data-l="Ngoài kho">${x.n}</td></tr>`).join('')}</tbody></table></div>`,
 };
 const cung=dongCung(bangDV(),r.ten),m=cung[0]||{},co=k=>m[k]||GACH,chuHan=hanNhom(r),sp1=r.ten2[mon(r)[0]]?.sp;
 const ngayGan=r.ls.at(-1),KH='rounded-xl border border-line-table bg-card p-5',TD='mb-2 text-small font-semibold uppercase tracking-wide text-muted-foreground';
 const d1=(k,v)=>`<div class="grid grid-cols-3 gap-x-3 border-b border-dashed border-line-table py-2 text-body last:border-0"><span class="text-muted-foreground">${k}</span><div class="col-span-2 min-w-0 break-words">${v||GACH}</div></div>`;
 const o2=(k,v)=>`<div><div class="text-small text-muted-foreground">${k}</div><div class="mt-1 text-body">${v}</div></div>`,so1=v=>`<span class="text-heading tabular-nums">${v}</span>`;
 const theoCon='<span class="text-muted-foreground">Theo từng sản phẩm con</span>';
 const phieu=(l,ten)=>{const ds=px.filter(p=>p.l===l);return`<section class="rounded-xl bg-card p-5 shadow-sm"><h2 class="mb-3 text-heading font-semibold">${ten} (${ds.length})</h2>${ds.length?`<ul class="grid divide-y">${ds.map(p=>`<li class="py-2 first:pt-0 last:pb-0"><button type="button" data-ro="di|/ro/phieu/${p.id}" class="flex w-full flex-wrap items-center gap-x-2 gap-y-1 text-left hover:underline"><span class="min-w-0 flex-1 truncate font-medium">${p.id} · ${t(p.con.length?gomNoi(p.con):p.noi)}</span><span class="rfc">${ttPhieu(p)}</span></button><p class="text-caption text-muted-foreground tabular-nums">${p.t} · đã xuất ${Object.values(p.xuat).reduce((a,b)=>a+b,0)} món · chưa trả ${tong(p.con)}</p></li>`).join('')}</ul>`:'<p class="text-small text-muted-foreground">Chưa có phiếu nào.</p>'}</section>`};
 const nhomCung=S.ro.filter(x=>x.ten===r.ten),the=[...nhomCung.map(x=>({epc:x.epc,nhom:1,di:'/ro/'+x.id,tt:ttNhom(x),nay:x===r})),...cung.map(c=>{const d=document.createElement('div');d.innerHTML=c['Sản phẩm / Mã EPC']||Object.values(c).find(v=>/font-mono/.test(v))||'';const e=chu($('.font-mono',d)),k=Object.values(R.mau).find(x=>/\/samples\/[^/]+\/units\/[^/]+$/.test(x)&&!/\/new$/.test(x));return{epc:e,di:k?k.slice(goc().length).replace(/[^/]+$/,e):'',tt:c['Trạng thái']||''}})];
 if(laMay()){const ds=px.length,info=[['Định danh',[['Shop ID',co('Shop ID')],['Item ID',co('Item ID')],['Mã vận đơn',t(r.nh?.vd)],['Phân loại',mon(r).map(i=>t(tenMon(r,i))).join(', ')],['Thương hiệu',t(hieu(sp1))]]],
   ['Ngành hàng và bán',['Ngành','Danh mục cấp 1','Danh mục cấp 2','Tên shop','Link sản phẩm'].map(k=>[k,co(k)])],
   ['Lưu kho và tình trạng',[['PIC chính','LUCKY'],['Khu vực',t(r.kv)],['Đơn vị',co('Đơn vị')],['Mục đích',nhanMuc(r)],['Tình trạng nhận',`${tong(r.kho,x=>x.tt===TT[0])} nguyên seal, ${tong(r.kho,x=>x.tt===TT[1])} đã dùng`],['Ghi chú',t(r.nh?.gc)]]]];
  const MT={con:()=>`<div class="ro-tab">${[['mon','Đang có'],['dot','Đợt nhập']].map(([k,v])=>`<button type="button" data-ro="tab|${k}" class="${k===tab?'on':''}">${v}</button>`).join('')}</div>${than[tab]()}`,
   tt:()=>info.map(([h,ds])=>`<h3>${h}</h3><dl>${ds.map(([k,v])=>`<div><dt>${k}</dt><dd>${v||GACH}</dd></div>`).join('')}</dl>`).join('')+`<details class="rom-xem"><summary>Các thẻ cùng sản phẩm · ${the.length}</summary><ul class="rom-cung">${the.map(x=>`<li><button type="button" ${x.di?`data-ro="di|${t(x.di)}"`:''} class="${x.nay?'nay':''}">${x.nhom?NHOM:''}<span class="e">${x.epc}</span>${x.tt}</button></li>`).join('')}</ul></details>`,
   ls:()=>`<ul class="rom-ls">${r.ls.map((x,i)=>`<li><i style="background:${i?'#b9bec4':'#f2c200'}"></i><div><b>${t(x.v)}</b><small>${t(x.ai)} · ${x.t}</small></div></li>`).join('')}</ul>`,
   px:()=>[['studio','Xuất studio'],['muon','Khoản mượn'],['vc','Vận chuyển']].map(([l,ten])=>{const d=px.filter(p=>p.l===l);return`<h3>${ten} (${d.length})</h3>${d.length?`<ul class="rom-px">${d.map(p=>`<li><button type="button" data-ro="di|/ro/phieu/${p.id}"><span><b>${p.id} · ${t(p.con.length?gomNoi(p.con):p.noi)}</b><small>${p.t} · xuất ${Object.values(p.xuat).reduce((a,b)=>a+b,0)} · chưa trả ${tong(p.con)}</small></span>${ttPhieu(p)}</button></li>`).join('')}</ul>`:'<p class="ro-g">Chưa có phiếu nào.</p>'}`}).join('')};
  if(!MT[mtab])mtab='con';
  V.innerHTML=`<div class="rfc rom"><nav class="rom-nav"><button type="button" data-ro="di|${dsDonVi()}" aria-label="Quay lại Đơn vị">‹</button><b>Chi tiết nhóm</b><button type="button" class="rom-ic" data-ro="di|/ro/${r.id}?sua=1" aria-label="Sửa thông tin">${ve20(H_SUA)}</button>${menuNhom(r)}</nav>
  <section class="rom-dau"><div class="rom-t"><span class="rom-hinh">${anhDau(r)?`<img src="${t(anhDau(r))}" alt="">`:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${hinhKieu('chung')}</svg>`}</span><div><h1>${t(r.ten)}</h1><p>${NHOM}<span class="e">${r.epc}</span></p></div></div>
  <div class="rom-so"><div><b>${tong(r.kho)}</b><small>Trong kho</small></div><div><b>${tong(n)}</b><small>Ngoài kho</small></div><div><b>${mon(r).length}</b><small>Sản phẩm con</small></div></div>
  <details class="rom-nhan"><summary>Trạng thái từng món</summary><div>${ttNhom(r)}</div></details><p class="rom-phu">HSD gần nhất <b>${chuHan||'–'}</b> · Gán ${ngayGan.m?thg(new Date(ngayGan.m)):ngayGan.t}</p></section>
  ${tong(r.kho)?`<div class="rom-lam"><button type="button" data-ro="di|/studio-checkouts/new?ro=${r.id}">Mang ra studio</button><button type="button" data-ro="di|/loans/new?ro=${r.id}">Cho mượn</button><button type="button" data-ro="di|/shipments/new?ro=${r.id}">Vận chuyển</button></div>`:''}
  <div class="rom-tabs" role="tablist">${[['con','Sản phẩm con'],['tt','Thông tin'],['ls','Lịch sử'],['px','Phiếu'+(ds?` (${ds})`:'')]].map(([k,v])=>`<button type="button" role="tab" aria-selected="${k===mtab}" data-ro="mtab|${k}">${v}</button>`).join('')}</div>
  <section class="rom-than ro-the ro-deu">${MT[mtab]()}</section></div>`;
  document.title=r.epc+' – Prototype';return}
 V.innerHTML=`<div class="mb-3 flex flex-wrap items-center justify-between gap-3"><nav aria-label="${r.epc}" class="flex min-w-0 items-center gap-2"><button type="button" data-ro="di|${dsDonVi()}" aria-label="Quay lại Đơn vị" class="flex size-6 shrink-0 items-center justify-center rounded-md border bg-card text-muted-foreground hover:bg-accent hover:text-foreground">‹</button><button type="button" data-ro="di|${dsDonVi()}" class="truncate text-body text-muted-foreground hover:underline">Đơn vị</button><span class="text-muted-foreground">›</span><h1 class="truncate text-body font-semibold">${r.epc}</h1></nav><div class="flex items-center gap-2">${nutP(`di|/ro/${r.id}?sua=1`,'Sửa thông tin',H_SUA,BC)}${menuNhom(r)}</div></div>
 <div class="grid gap-4 ro-cot"><section class="flex flex-wrap items-center gap-4 rounded-xl bg-sidebar p-4 text-sidebar-foreground"><span class="flex size-14 shrink-0 items-center justify-center rounded-xl bg-sidebar-primary text-sidebar-primary-foreground"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="size-7">${hinhKieu('chung')}</svg></span><div class="min-w-0 flex-1"><div class="flex items-center gap-1.5 text-caption text-sidebar-foreground/70">Mã EPC ${NHOM}</div><div class="font-mono text-heading font-semibold tracking-wide break-all">${r.epc}</div><div class="mt-1 flex flex-wrap gap-x-5 gap-y-1 text-caption text-sidebar-foreground/70"><span>Ngày gán <b class="font-semibold text-sidebar-foreground">${ngayGan.m?thg(new Date(ngayGan.m)):ngayGan.t}</b></span><span>Người gán <b class="font-semibold text-sidebar-foreground">${t(ngayGan.ai)}</b></span><span>Lần quét gần nhất <b class="font-semibold text-sidebar-foreground">${r.ls[0].t}</b></span></div></div><div class="flex flex-col items-end gap-2">${ttNhom(r)}</div></section>
 <section class="grid gap-6 rounded-xl border border-line-table bg-card p-6 lg:grid-cols-4"><div class="flex shrink-0 items-center justify-center overflow-hidden bg-muted aspect-square size-auto w-full rounded-xl ro-bia">${anhDau(r)?`<img src="${t(anhDau(r))}" alt="" class="size-full object-cover">`:ANH0}</div><div class="min-w-0 lg:col-span-3"><h2 class="text-heading font-semibold">${t(r.ten)}</h2><div class="mt-4 flex flex-wrap ro-so5 border-y border-line-table py-4">${o2('Trong kho',so1(tong(r.kho)+' món'))}${o2('Ngoài kho',so1(tong(n)+' món')+(n.length?`<div class="mt-1">${oNgoai(n)}</div>`:''))}${o2('Sản phẩm con',so1(mon(r).length))}${o2('Giá deal',so1('—'))}${o2('Giá gốc',so1('—'))}</div><div class="grid gap-4 py-4 sm:grid-cols-3">${o2('PIC chính','LUCKY')}${o2('HSD gần nhất',chuHan||GACH)}${o2('Mã vận đơn',t(r.nh?.vd)||GACH)}</div></div></section>
 <div class="grid gap-4 lg:grid-cols-3"><section class="${KH}"><h2 class="${TD}">Định danh</h2>${d1('Shop ID',co('Shop ID'))}${d1('Item ID',co('Item ID'))}${d1('Mã canonical','')}${d1('Mã vận đơn',t(r.nh?.vd))}${d1('Tên sản phẩm',t(r.ten))}${d1('Phân loại (màu/size)',mon(r).map(i=>t(tenMon(r,i))).join(', '))}${d1('Thương hiệu',t(hieu(sp1)))}</section>
 <section class="${KH}"><h2 class="${TD}">Ngành hàng &amp; bán</h2>${['Ngành','Danh mục cấp 1','Danh mục cấp 2','Tên shop','Link sản phẩm','Link hình sản phẩm'].map(k=>d1(k,co(k))).join('')}${d1('Giá gốc','')}${d1('Giá deal','')}</section>
 <section class="${KH}"><h2 class="${TD}">Phụ trách, lưu kho &amp; tình trạng</h2>${d1('PIC chính','LUCKY')}${d1('Khu vực',t(r.kv))}${d1('Đơn vị',co('Đơn vị'))}${d1('Mục đích sử dụng',nhanMuc(r))}${d1('HSD',chuHan?`${chuHan} <span class="text-muted-foreground">(gần nhất)</span>`:'')}${d1('Tình trạng nhận',`${tong(r.kho,x=>x.tt===TT[0])} nguyên seal, ${tong(r.kho,x=>x.tt===TT[1])} đã dùng`)}${d1('Ngày mở bao bì',theoCon)}${d1('Thời hạn sau mở',theoCon)}${d1('Ghi chú tình trạng sản phẩm',theoCon)}${d1('Ghi chú',t(r.nh?.gc))}</section></div>
 <div class="rfc"><section class="ro-the ro-deu"><h2>Sản phẩm con</h2><div class="ro-tab">${[['mon','Đang có'],['dot','Đợt nhập']].map(([k,v])=>`<button type="button" data-ro="tab|${k}" class="${k===tab?'on':''}">${v}</button>`).join('')}</div>${than[tab]()}</section></div>
 <div class="grid gap-4 lg:grid-cols-2"><section class="${KH}" id="roLs"><h2 class="${TD}">Lịch sử thẻ</h2><ul class="grid">${r.ls.map((x,i)=>`<li class="flex items-start gap-3 border-b border-dashed border-line-table py-2 last:border-0"><span class="mt-1.5 size-2 shrink-0 rounded-pill" style="background:${i?'#b9bec4':'#f2c200'}" aria-hidden="true"></span><div class="min-w-0 flex-1 text-caption"><div class="font-medium break-words">${t(x.v)}</div><div class="text-muted-foreground">${t(x.ai)}</div></div><time class="shrink-0 text-caption tabular-nums text-muted-foreground">${x.t}</time></li>`).join('')}</ul></section>
 <section class="${KH}"><h2 class="${TD}">Các thẻ cùng sản phẩm · ${the.length} thẻ</h2><ul class="grid gap-1 ro-cung">${the.map(x=>`<li><button type="button" ${x.di?`data-ro="di|${t(x.di)}"`:''} class="flex w-full items-center gap-2 rounded-md px-2 py-2 text-left text-caption hover:bg-muted ${x.nay?'bg-muted':''}">${x.nhom?NHOM:''}<span class="min-w-0 flex-1 truncate font-mono">${x.epc}${x.nay?' <span class="font-sans text-muted-foreground">(đang xem)</span>':''}</span>${x.tt}</button></li>`).join('')}</ul></section></div>
 <div class="grid gap-4 lg:grid-cols-3">${phieu('muon','Khoản mượn')}${phieu('studio','Xuất studio')}${phieu('vc','Vận chuyển')}</div></div>`;
 document.title=r.epc+' – Prototype';if(cuoi)setTimeout(()=>$('#roLs')?.scrollIntoView({block:'center'}),50)}

/* ---------- sửa thông tin nhóm: dùng form Sửa của đơn vị, tình trạng và hạn sửa theo từng sản phẩm con ---------- */
function trangSua(r){const V=vung(),u=Object.keys(R.trang).find(x=>/\/units\/[^/]+\/edit$/.test(x)&&doc(R.trang[x].m).includes(SP[0][1]));if(!u)return trangRo(r);V.innerHTML=doc(R.trang[u].m);
 const f=$('form',V),ve=`di|/ro/${r.id}`,the=ten=>$$('label',f).find(x=>chu(x).replace(/\s*\*$/,'')===ten)?.closest('[data-slot=field]'),card=ten=>$$('[data-slot=card]',f).find(x=>chu($('[data-slot=card-title]',x)).includes(ten));
 $$('nav a',V).forEach(a=>{a.removeAttribute('href');a.dataset.ro=ve;a.style.cursor='pointer';if(!$('svg',a))a.textContent=r.epc;else{a.title=r.epc;a.setAttribute('aria-label','Quay lại '+r.epc)}});
 const ma=$$('span',f).find(x=>!x.children.length&&/^[0-9A-F]{24}$/.test(chu(x)));ma.innerHTML=`<span class="inline-flex items-center gap-1.5">${NHOM}${r.epc}</span>`;
 const khac=r.ten!==SP[0][1],gt={'Tên sản phẩm':r.ten,'Thương hiệu':spNhom(r)[2]||'—','Vị trí':r.kv};$$('dl dt',f).forEach(d=>{const k=chu(d),o=d.nextElementSibling;if(gt[k])o.textContent=gt[k];else if(khac)o.textContent=k==='PIC chính'?'LUCKY':'—'});
 // tình trạng và hạn nằm ở từng sản phẩm con
 card('Tình trạng nhận')?.remove();card('Hạn dùng')?.remove();
 const coAnh={},pl=r.kho.map(x=>{const a=coAnh[x.it]?[]:[...(r.ten2[x.it].anh||[])];coAnh[x.it]=1;return{goc:x,it:x.it,n:tenMon(r,x.it),q:x.q,tc:x.tc?x.tc.split(', '):[x.tt===TT[1]?TC[2]:TC[0]],gc:x.gc||'',hsd:x.hsd||'',mo:x.mo||'',pao:x.pao||'',dv:x.dv||'tháng',anh:a}}),cu1=pl.map(sach),m=document.createElement('div');m.className='ro-sua';the('Phân loại size, màu...').replaceWith(m);
 if(pl.length){dsMon(m,{pl:()=>pl,chung:true,sua:true,ten:()=>r.ten,doi(){}});
  // cùng một mã thì cùng một tên: sửa một dòng, các dòng kia theo
  m.addEventListener('input',e=>{if(e.target.dataset.f!=='n')return;const i=+e.target.closest('.mon-r').dataset.i;pl.forEach((x,j)=>{if(j!==i&&x.it===pl[i].it){x.n=pl[i].n;$(`.mon-r[data-i="${j}"] [data-f=n]`,m).value=x.n}})})}
 else m.innerHTML='<p class="text-small text-muted-foreground">Nhóm không còn món nào trong kho để sửa.</p>';
 const gc=$('textarea',the('Ghi chú')),vd=$('input',the('Mã vận đơn nhận')),kv=$('select',the('Khu vực')),ng=$('button',the('Ngày nhận'));
 gc.value=r.nh?.gc||'';vd.value=r.nh?.vd||'';kv.innerHTML=[...new Set([r.kv,...KV])].map(x=>`<option${x===r.kv?' selected':''}>${t(x)}</option>`).join('');
 // nhóm nhập nhiều đợt thì mỗi đợt một ngày, không sửa chung được
 const tatCa=[...r.kho,...phieuCua(r).flatMap(p=>p.con),...(r.roi||[])],dot=[...new Set(tatCa.map(x=>x.d))],ngay0=dot[0]+' '+(r.gn||(/^\d\d:\d\d/.exec(r.ls.at(-1).t)||['00:00'])[0]);
 ng.firstChild.textContent=dot.length>1?`${dot.length} đợt nhập`:ngay0;if(dot.length>1){ng.disabled=true;ng.title=dot.join(', ')}
 const o=$$('[aria-label="Mục đích sử dụng"] [role=checkbox]',f),kOn=o.find(x=>x.getAttribute('aria-checked')==='true')?.className,kOff=o.find(x=>x.getAttribute('aria-checked')!=='true').className,dat1=(x,b)=>{x.setAttribute('aria-checked',b);x.className=b?kOn:kOff};
 const cuMuc=r.nh?.muc||[];o.forEach(x=>{x.removeAttribute('data-k');dat1(x,cuMuc.includes(chu(x)));x.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();dat1(x,x.getAttribute('aria-checked')!=='true')})});
 const nutF=ten=>$$('button',V).filter(x=>chu(x)===ten).pop(),bam=(b,g)=>{b.removeAttribute('data-k');b.type='button';b.disabled=false;b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();g()})};
 f.addEventListener('submit',e=>e.preventDefault());bam(nutF('Hủy'),()=>di2('/ro/'+r.id));bam(nutF('Lưu'),()=>{
  if(pl.length){const x=thieuMon(true);if(x.length)return nhan('Còn thiếu: '+x.join(', '));
   const ten={};for(const y of pl)ten[y.it]=y.n.trim();const d=mon(r).map(i=>bo(ten[i]||tenMon(r,i)));if(new Set(d).size<d.length)return nhan('Hai sản phẩm con đang trùng tên phân loại')}
  const doi=[],ss=(k,a,b)=>{if((a||'')!==(b||''))doi.push(`${k} ${a||'trống'} → ${b||'trống'}`)},muc=o.filter(x=>x.getAttribute('aria-checked')==='true').map(chu),ngM=chu(ng);
  if(dot.length<2)ss('ngày nhận',ngay0,ngM);ss('mã vận đơn',r.nh?.vd,vd.value.trim());ss('mục đích',cuMuc.join(', '),muc.join(', '));ss('khu vực',r.kv,kv.value);ss('ghi chú',r.nh?.gc,gc.value.trim());
  const moi=pl.map(sach),daTen={};moi.forEach((x,i)=>{const c=cu1[i],y=pl[i],truoc=doi.length,it=y.it;if(x.n!==c.n&&!daTen[it]){daTen[it]=1;ss('tên',c.n,x.n)}
   const v=[];[['tc','tình trạng'],['gc','ghi chú tình trạng'],['hsd','HSD'],['mo','ngày mở'],['pao','PAO']].forEach(([k,l])=>{const g=z=>k==='pao'?(z.pao?z.pao+' '+z.dv:''):z[k];if(g(x)!==g(c))v.push(`${l} ${g(c)||'trống'} → ${g(x)||'trống'}`)});if(v.length)doi.push(`${x.q} ${x.n}: ${v.join(', ')}`)});
  const anh={};pl.forEach(x=>(anh[x.it]??=[]).push(...x.anh));const doiAnh=Object.keys(anh).filter(i=>anh[i].join()!==(r.ten2[i].anh||[]).join());doiAnh.forEach(i=>doi.push('ảnh '+pl.find(x=>x.it===i).n));
  if(!doi.length){di2('/ro/'+r.id);return setTimeout(()=>nhan('Không có gì thay đổi'),250)}
  if(dot.length<2&&ngM!==ngay0){const[d,g]=ngM.split(' ');tatCa.forEach(x=>x.d=d);r.gn=g}
  r.nh={...r.nh,muc,vd:vd.value.trim(),gc:gc.value.trim()};r.kv=kv.value;
  moi.forEach((x,i)=>{const y=pl[i].goc,ds=S.ma[r.ten2[y.it].sp]||[],k=ds.indexOf(tenMon(r,y.it));if(k>=0)ds[k]=x.n;r.ten2[y.it].n=x.n});Object.keys(anh).forEach(i=>r.ten2[i].anh=anh[i].slice(0,MAXA));
  const khoMoi=[];moi.forEach((x,i)=>{const g=pl[i].goc;if('tc,gc,hsd,mo,pao'.split(',').some(k=>x[k]!==cu1[i][k])||x.dv!==cu1[i].dv)Object.assign(g,{tt:x.tt,tc:x.tc===TC[0]?'':x.tc,gc:x.gc,hsd:x.hsd,mo:x.mo,pao:x.pao,dv:x.dv});const c=khoMoi.find(z=>(z.nhan||'')===(g.nhan||'')&&['it','d','hsd','tt','gc','mo','pao','dv','tc'].every(k=>(z[k]||'')===(g[k]||'')));c?c.q+=g.q:khoMoi.push(g)});r.kho=khoMoi;
  ghi(r,'Sửa thông tin: '+doi.join('; '));xong('/ro/'+r.id,'Đã lưu thông tin nhóm')});
 document.title='Sửa '+r.epc+' – Prototype'}

/* ---------- trang chi tiết phiếu ---------- */
const ttPhieu=p=>p.cbi?huy('Đang chuẩn bị','v'):p.cho?huy('Chờ duyệt','c'):p.con.length?huy(Object.keys(p.tra).length?'Đã trả một phần':({studio:'Đang ở studio',muon:'Đang mượn',vc:'Đang giao'})[p.l],'v'):huy(p.mat&&!Object.keys(p.tra).length?'Thất lạc':p.l==='studio'?'Đã mang về':'Đã trả','x');
let trave=false,quetDung=false;
const the2=(ten,h)=>`<div class="flex flex-col gap-4 rounded-xl bg-card py-4 text-card-foreground shadow-sm sm:gap-6 sm:py-6 border-0"><div class="px-4 sm:px-6"><div class="font-semibold text-heading">${ten}</div></div><div class="px-4 sm:px-6">${h}</div></div>`;
const dlTT=ds=>`<dl class="grid grid-cols-3 gap-x-4 gap-y-2 text-body">${ds.filter(Boolean).map(([k,v])=>`<div class="contents"><dt class="text-muted-foreground">${k}</dt><dd class="col-span-2 min-w-0 break-words">${v||GACH}</dd></div>`).join('')}</dl>`;
const BTN='inline-flex shrink-0 items-center justify-center text-sm font-medium whitespace-nowrap transition-all h-control gap-1.5 rounded-lg px-2.5 ',BC=BTN+'bg-primary text-primary-foreground hover:bg-primary/90',BV=BTN+'border bg-transparent shadow-xs hover:bg-accent';
const ve20=d=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="size-4">${d}</svg>`;
const nutP=(v,ten,hinh,k)=>`<button type="button" class="${k}" data-ro="${v}">${ve20(hinh)}${ten}</button>`;
const H_VE='<path d="m19.5 4.5-15 15m0 0h11.25m-11.25 0V8.25"/>',H_SUA='<path d="m16.862 4.487 1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Zm0 0L19.5 7.125M18 14v4.75A2.25 2.25 0 0 1 15.75 21H5.25A2.25 2.25 0 0 1 3 18.75V8.25A2.25 2.25 0 0 1 5.25 6H10"/>',H_MAT='<path d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z"/>',H_OK='<path d="m4.5 12.75 6 6 9-13.5"/>';
function trangPhieu(p){const V=vung(),r=roi(p.ro),L=LOAI[p.l],con=tong(p.con),hieu1=t(hieu(r.ten2[mon(r)[0]]?.sp)),ve=p.ls.find(x=>/^(Mang về|Đã trả)$/.test(x.viec)),giaoL=p.ls.find(x=>/^(Mang ra|Đã giao|Giao cho)/.test(x.viec)),tao1=p.ls.at(-1);
 const ten=p.l==='vc'?p.id:r.ten+(p.l==='studio'?' · '+p.noi:''),lk=`<button type="button" data-ro="di|/ro/${r.id}" class="text-left text-inherit hover:text-link hover:underline">${t(r.ten)}</button>`,epc=`<span class="inline-flex flex-wrap items-center gap-1.5">${NHOM}<button type="button" data-ro="di|/ro/${r.id}" class="font-mono break-all text-left text-link hover:underline">${r.epc}</button></span>`;
 const mons=p.cho||p.cbi?p.yc.map(y=>`${t(tenMon(r,y.it))} ${t(chuTT(y))}: ${y.q}`):Object.keys(p.xuat).map(it=>{const v=p.tra[it]||0,m=p.mat?.[it]||0;return`${t(tenMon(r,it))}: ${p.xuat[it]}${v?` · đã ${p.l==='studio'?'mang về':'trả'} ${v}`:''}${m?` · thất lạc ${m}`:''}`}),sp=['Sản phẩm con',mons.map(x=>`<div>${x}</div>`).join('')];
 const noi=[...new Set(p.con.map(x=>x.noi))],vt=noi.length>1?gomNoi(p.con):noi[0]||p.noi,nay=x=>x?`${x.t} · ${t(x.ai)}`:'';
 const viec=p.cho?nutP('duyet|'+p.id,'Duyệt và bàn giao',H_OK,BC):con&&!p.cbi?nutP('trave|1',p.l==='studio'?'Mang về kho':'Nhập lại kho',H_VE,BC)+(p.l==='studio'?nutP('mochuyen|'+p.id,'Sửa',H_SUA,BV):'')+nutP('matp|'+p.id,'Báo thất lạc',H_MAT,BV+' text-danger'):'';
 const tt={studio:()=>[['Đơn vị',epc],sp,['Vị trí',t(vt)],['Ra từ',nay(giaoL)],['Hạn',t(p.han)||'Không hạn'],['Ghi chú',t(p.gc)],ve&&!con&&['Mang về lúc',nay(ve)]],
  muon:()=>[['Người mượn',t(p.noi)],p.loai&&['Loại',t(p.loai)],p.sdt&&['SĐT (lúc mượn)',t(p.sdt)],['Mục đích',t(p.gc)],['Đơn vị',epc],sp,['Yêu cầu lúc',`${tao1.t} bởi ${t(tao1.ai)}`],giaoL&&['Cho mượn lúc',giaoL.t],['Hạn trả',t(p.han)],ve&&!con&&['Trả lúc',ve.t]],
  vc:()=>[['Lý do',t(p.gc)],['Người nhận',t(p.noi)],['Người gửi',t(p.ai)],['Tạo',nay(tao1)],giaoL&&['Gửi',giaoL.t]]}[p.l]();
 const ls=the2('Lịch sử',`<ol class="relative ml-2 grid gap-4 border-l border-border pl-5">${[...p.ls].reverse().map(x=>`<li class="relative"><span aria-hidden="true" class="absolute -left-6.5 top-1.5 size-2.5 rounded-full bg-primary"></span><div class="flex flex-wrap items-baseline gap-x-2 text-sm"><span class="font-medium">${t(x.viec||x.v)}</span><span class="text-muted-foreground">bởi ${t(x.ai)}</span><time class="text-xs text-muted-foreground">${x.t}</time></div>${x.viec&&x.v?`<p class="text-sm text-muted-foreground">${t(x.v)}</p>`:''}</li>`).join('')}</ol>`);
 const dv=the2('Đơn vị (1)',`<div class="flex items-start gap-3 py-2">${anhNho(r)}<div class="grid min-w-0 flex-1 gap-0.5"><div>${lk}</div><div class="flex flex-wrap items-center gap-x-3 text-caption text-muted-foreground">${epc}<span>${hieu1}</span></div><div class="text-caption text-muted-foreground">${mons.join(', ')}</div></div></div>`);
 const nhanP=`<span class="rfc">${ttPhieu(p)}</span>`,dau={
  studio:`<div class="mb-4 flex flex-wrap items-center gap-3">${anhNho(r,'rounded-md bg-muted size-16')}<h1 class="min-w-0 text-title font-semibold">${lk}</h1>${nhanP}<span class="text-muted-foreground">${hieu1}</span></div>`,
  muon:`<div class="mb-4 min-w-0"><div>${nhanP}</div><h2 class="mt-1 text-title font-semibold">${lk}<span class="font-normal text-muted-foreground"> · ${hieu1}</span></h2><p class="text-body text-muted-foreground">${t(p.noi)}</p></div>`,
  vc:`<div class="mb-4 min-w-0"><div class="flex flex-wrap items-center gap-2"><span class="font-mono text-title font-semibold">${p.id}</span>${nhanP}</div><p class="text-body text-muted-foreground">${t(p.gc)} · ${t(p.noi)}</p></div>`}[p.l];
 V.innerHTML=`<div class="mb-3 flex flex-wrap items-center justify-between gap-3"><nav aria-label="${t(ten)}" class="flex min-w-0 items-center gap-2"><button type="button" data-ro="di|${dsPhieu(p.l)}" aria-label="Quay lại ${L[0]}" class="flex size-6 shrink-0 items-center justify-center rounded-md border bg-card text-muted-foreground hover:bg-accent hover:text-foreground">‹</button><button type="button" data-ro="di|${dsPhieu(p.l)}" class="shrink-0 text-body text-muted-foreground hover:underline">${L[0]}</button><span class="text-muted-foreground">›</span><h1 class="truncate text-body font-semibold">${t(ten)}</h1></nav></div>
 ${dau}<div class="grid gap-4 lg:grid-cols-5"><div class="grid min-w-0 content-start gap-4 lg:col-span-2">${viec?the2('Thao tác',`<div class="flex flex-wrap gap-2">${viec}</div>`):''}${the2(p.l==='muon'?'Thông tin khoản mượn':'Thông tin',dlTT(tt))}</div><div class="grid min-w-0 content-start gap-4 lg:col-span-3">${p.l==='vc'?dv:''}${ls}</div></div>`;
 document.title=ten+' – Prototype';if(trave&&con)hopTra(p)}
function hopTra(p){const r=roi(p.ro),hang={};p.con.forEach(x=>{const k=x.it+'|'+x.noi;(hang[k]??={it:x.it,noi:x.noi,a:0,q:0});hang[k].q+=x.q;if(x.tt===TT[0])hang[k].a+=x.q});const H=trangPhieu.H=Object.values(hang);
 const ve=p.l==='studio'?'Mang về':'Nhập lại kho';
 hop(`<h2>${ve} ${tong(p.con)} món</h2><p class="ro-g">Đếm hàng nhận về theo từng tình trạng. Về thiếu cũng được, phần còn lại vẫn nằm ở phiếu.</p>
 ${H.map((h,i)=>`<div class="ro-tra1"><div><b>${t(tenMon(r,h.it))}</b><small>${t(h.noi)} · chưa về ${h.q}</small></div><div class="ro-hai">${f1('Nguyên seal',dem('a'+i,h.a))}${f1('Đã dùng',dem('b'+i,h.q))}</div></div>`).join('')}
 ${f1('Ghi chú sử dụng',o1('gc',Q.gc||'','Đã dùng bao nhiêu…'))}
 <div class="ro-mo2" id="roMo" hidden><p>Có món mang đi còn nguyên seal, nay về đã dùng. Ghi ngày mở để hệ thống tính hạn mới.</p><div class="ro-hai">${f1(MO,oNgay('data-ri="mo"',Q.mo||''))}${f1('Thời hạn sau mở (PAO)',`<span class="ro-pao">${o1('pao',Q.pao||'','Nếu có','inputmode="numeric"')}${chon('dv',DV,Q.dv||'tháng')}</span>`)}</div></div>
 <div class="ro-quet ${quetDung?'ok':''}">${SONG}<span>${quetDung?`Đúng nhóm <b>${t(r.ten)}</b>`:'Quét thẻ của nhóm để chắc là trả đúng nhóm'}</span>${quetDung?'':nut('quettra','Giả lập quét thẻ nhóm')}</div>
 <div class="ro-cuoi"><span id="roTom"></span>${nut('dong','Hủy')}${nut('nhanve|'+p.id,ve,'p','id="roOk"')}</div>`);
 sauDem=k=>{if(!trave||!$('#roOk'))return;if(k){const i=k.slice(1),h=H[i];if(h&&(Q['a'+i]||0)+(Q['b'+i]||0)>h.q){const kia=(k[0]==='a'?'b':'a')+i;Q[kia]=h.q-Q[k];const e=$(`[data-rq="${kia}"]`);if(e)e.value=Q[kia]}}
  $('#roMo').hidden=!H.some((h,i)=>(Q['b'+i]||0)>h.q-h.a);
  const n=H.reduce((a,h,i)=>a+(Q['a'+i]||0)+(Q['b'+i]||0),0),b=$('#roOk'),th=[n?'':'số lượng',quetDung?'':'quét thẻ nhóm'].filter(Boolean);$('#roTom').textContent=th.length?'Còn thiếu: '+th.join(', '):`${ve} ${n} món`;b.disabled=th.length>0};
 sauDem()}

/* ---------- danh sách dòng của Thẻ chung và Không thẻ (web và máy quét dùng chung) ----------
   mỗi dòng = những món giống hệt nhau: {n,q,tc:[tình trạng],gc,hsd,mo,pao,dv} và 2 ô tick aH (chép HSD), aM (chép ngày mở + PAO) cho tất cả dòng; phần hạn dùng giữ đúng các trường, chữ và cách tính của form cũ. Khác hạn, tình trạng hay ghi chú thì tách dòng */
const DV=['ngày','tháng','năm'],CAN=90; // cận date: còn từ 90 ngày trở xuống (BR-17)
const ANH='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h3l2-2.500h6L17 8h3a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13" r="3.500"/></svg>';
const LICH='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>';
const oNgay=(x,v,tat)=>`<span class="ro-ng"><input class="ro-i" data-ngay ${x} value="${t(v)}" placeholder="dd/mm/yyyy" inputmode="numeric" maxlength="10" autocomplete="off" ${tat?'disabled':''}><button type="button" data-lich aria-label="Mở lịch" ${tat?'disabled':''}>${LICH}</button></span>`;
let M=null;
const sach=x=>{const l=x.tc||[TC[0]];return{n:x.n.trim(),q:x.q,tt:nhomTT(l),tc:l.join(', '),gc:(x.gc||'').trim(),hsd:x.hsd||'',mo:x.mo||'',pao:x.pao||'',dv:x.pao?x.dv||'tháng':'',anh:x.anh||[]}};
const gop=ds=>ds.map(sach).reduce((a,x)=>{const c=a.find(y=>['n','tc','gc','hsd','mo','pao','dv'].every(k=>k==='n'?bo(y.n)===bo(x.n):y[k]===x[k]));if(c){c.q+=x.q;c.anh=[...c.anh,...x.anh]}else a.push(x);return a},[]);
const canGC=x=>x.tc.includes(TC[2]); // Đã dùng thử thì bắt buộc ghi chú
const thg=d=>`${d.getDate()} thg ${d.getMonth()+1}, ${d.getFullYear()}`;
const hanDong=x=>hanMo(x)?'Hạn sau mở: <b>'+thg(hanDung(x))+'</b>':''; // chưa đủ ngày mở và PAO thì để trống
const canDate=x=>{const d=dmy(x.hsd);if(!d)return'';const n=Math.round((d-new Date(new Date().toDateString()))/864e5);return n>CAN?'':`${n<0?'Đã hết hạn':n?`Còn ${n} ngày nữa hết hạn`:'Hết hạn hôm nay'}. Nên chọn dãy Kho cận date hoặc Kho thanh lý`};
const CHEP={aH:['hsd'],aM:['mo','pao','dv']};
function dsMon(el,c){M={el,...c};M.pl().forEach(x=>x.tc||=[TC[0]]);
 el.innerHTML=`<div class="mon"><div class="mon-d"><b>Sản phẩm con${M.chung?' <i>*</i>':''}</b></div>
<div id="plDs"></div><button type="button" class="ro-b r" id="plThem">＋ Thêm dòng</button><div class="mon-tong" id="plTong"></div></div>`;
 const e=el.firstChild,dong1=x=>x.closest('.mon-r'),cua=x=>M.pl()[+dong1(x).dataset.i];
 e.addEventListener('input',v=>{const i=v.target,k=i.dataset.f;i.classList.remove('loi');if(!k||k==='q'||k==='dv')return;const x=cua(i);x[k]=i.value;if(k==='n')veMa();if(/^(hsd|mo|pao)$/.test(k)){veHan(dong1(i),x);chepDi(x,k)}tomLai()});
 e.addEventListener('change',v=>{const i=v.target,k=i.dataset.f;
  if(i.dataset.themanh!==undefined){const x=cua(i),r=dong1(i);Promise.all([...i.files].filter(f=>/^image\//.test(f.type)).map(thuNho)).then(l=>{x.anh=[...(x.anh||[]),...l.filter(Boolean)].slice(0,MAXA);if(r.isConnected)veHA(r,x);else veDs()});return}
if(i.dataset.ap){const a=i.dataset.ap,x=cua(i);M.pl().forEach(y=>y[a]=false);x[a]=i.checked;chepDi(x);veTick();return tomLai()}
  if(!k)return;const x=cua(i);if(k==='q'){x.q=Math.max(1,Math.floor(+i.value)||1);i.value=x.q}else if(k==='dv'){x.dv=i.value;veHan(dong1(i),x);chepDi(x,k)}tomLai()});
 e.addEventListener('click',v=>{const b=v.target.closest('button');if(!b)return;if(b.id==='plThem')return themDong();const m=b.dataset.m;if(!m)return;v.stopPropagation();const r=dong1(b),i=+r.dataset.i,ds=M.pl();
  if(m==='gon'){M.mo=r.classList.contains('gon')?i:-1;return veGon()}if(m==='mott'){const h=$('.tt-ds',r),an=h.hidden;dongTT();h.hidden=!an;b.setAttribute('aria-expanded',an);if(an)h.scrollIntoView({block:'nearest'});return}
  dongTT(m==='tt'?r:null);
  // Còn nguyên không đi chung với mục khác; bỏ hết thì trở về Còn nguyên
  if(m==='tt'){const x=ds[i],k=TC[+b.dataset.k];x.tc=k===TC[0]?[k]:TC.filter(y=>y!==TC[0]&&(y===k?!x.tc.includes(k):x.tc.includes(y)));if(!x.tc.length)x.tc=[TC[0]];veTT(r,x);return tomLai()}
  if(m==='xoaanh'){ds[i].anh=ds[i].anh.filter((_,n)=>n!==+b.dataset.k);return veHA(r,ds[i])}
  if(m==='bo'){ds.splice(i,1);if(!ds.length)ds.push(dongMoi());veDs()}});
 e.addEventListener('keydown',v=>{if(v.key==='Escape')return dongTT();if(v.key!=='Enter'||v.target.tagName==='BUTTON')return;v.preventDefault();if(v.target.dataset.f&&!M.sua)themDong()});
 veDs()}
const dongTT=tru=>$$('.tt-ds:not([hidden])').forEach(h=>{const r=h.closest('.mon-r');if(r!==tru){h.hidden=true;$('.tt-nut',r).setAttribute('aria-expanded',false)}});
document.addEventListener('click',e=>{if(!e.target.closest?.('.tt'))dongTT()},true);
// ô tick "Áp dụng cho tất cả": dòng được tick làm gốc, sửa dòng gốc thì các dòng kia đổi theo; sửa tay ở dòng khác thì bỏ tick
function chepDi(x,k){const ds=M.pl();for(const a in CHEP){if(k&&!CHEP[a].includes(k))continue;
  if(!x[a]){if(k&&ds.some(y=>y[a])){ds.forEach(y=>y[a]=false);veTick()}continue}
  if(a==='aH'?!dmy(x.hsd):!x.mo&&!x.pao||x.mo&&!dmy(x.mo))continue;
  ds.forEach((y,i)=>{if(y===x)return;const r=$(`.mon-r[data-i="${i}"]`,M.el);CHEP[a].forEach(f=>{y[f]=x[f]||(f==='dv'?'tháng':'');const o=$(`[data-f=${f}]`,r);o.value=y[f];o.classList.remove('loi')});veHan(r,y)})}}
const veTick=()=>$$('[data-ap]',M.el).forEach(o=>o.checked=!!M.pl()[+o.closest('.mon-r').dataset.i][o.dataset.ap]);
const veHA=(r,x)=>{const l=x.anh||[];$('[data-anhs]',r).innerHTML=veAnh(l,x.n,true)+(l.length<MAXA?`<label class="anh-them"><input type="file" accept="image/*" multiple data-themanh aria-label="Thêm ảnh sản phẩm con">${ANH}<span>Thêm ảnh</span></label>`:'')};
const veHan=(r,x)=>{$('.mon-han',r).innerHTML=hanDong(x);const c=$('.mon-can',r);c.textContent=canDate(x)};
const veTT=(r,x)=>{$('.tt-nut',r).textContent=x.tc.join(', ');$('.tt-nut',r).title=x.tc.join(', ');$$('.tt-ds button',r).forEach((b,i)=>b.setAttribute('aria-checked',x.tc.includes(TC[i])));$('.sao',r).hidden=!canGC(x);if(!canGC(x))$('[data-f=gc]',r).classList.remove('loi')};
const veMa=()=>$$('.mon-ma',M.el).forEach((e,i)=>{const m=M.sua?M.pl()[i].it:M.chung?maXem(M.ten(),M.pl()[i].n,M.pl(),M.ma?.()).split(' · ')[0]:'';e.textContent=m;e.hidden=!/^SP-/.test(m)});
const tomLai=()=>{const ds=M.pl();$('#plTong',M.el).innerHTML=`<div><span>Số lượng</span><b>${tong(ds)}</b></div><div><span>Phân loại</span><b>${new Set(ds.map(x=>bo(x.n.trim())).filter(Boolean)).size}</b></div>`;M.doi()};
const tick=(a,ten)=>`<label class="mon-ap"><input type="checkbox" data-ap="${a}"><span>${ten}</span></label>`;
function veDs(){const d=$('#plDs',M.el),ds=M.pl();
 d.innerHTML=ds.map((x,i)=>`<div class="mon-r" data-i="${i}"><div class="mon-t"><b>${so(i+1)}</b><span class="mon-ma" hidden></span><button type="button" class="mon-tom" data-m="gon" aria-expanded="true"></button><button type="button" class="ro-x" data-m="bo" aria-label="Bỏ dòng này" title="Bỏ dòng này">×</button></div>
 <div class="anh-hg" data-anhs></div>
 <div class="l1"><label><span>Phân loại</span><input class="ro-i" data-f="n" value="${t(x.n)}" placeholder="${M.chung?'vd: Son hồng':'vd: 30ml'}"></label>
 <label><span>Số lượng</span><input class="ro-i n" data-f="q" type="number" min="1" value="${x.q}" ${M.sua?'disabled title="Số lượng chỉ đổi khi nhập, xuất, báo thất lạc hoặc tiêu hủy"':''}></label></div>
 <div class="l2"><div class="tt"><span>Tình trạng <i>*</i></span><button type="button" class="ro-i tt-nut" data-m="mott" aria-haspopup="true" aria-expanded="false"></button><div class="tt-ds" role="group" aria-label="Tình trạng" hidden>${TC.map((k,n)=>`<button type="button" role="checkbox" data-m="tt" data-k="${n}"><i></i>${k}</button>`).join('')}</div></div>
 <label><span>Ghi chú tình trạng <i class="sao" hidden>*</i></span><input class="ro-i" data-f="gc" value="${t(x.gc||'')}" placeholder="vd: móp góc hộp"></label></div>
 <div class="l3"><div><span>HSD</span>${oNgay('data-f="hsd" aria-label="HSD"',x.hsd||'')}</div>
 <div><span>${MO}</span>${oNgay(`data-f="mo" aria-label="${MO}"`,x.mo||'')}</div>
 <div><span>Thời hạn sau mở (PAO)</span><span class="ro-pao"><input class="ro-i" data-f="pao" inputmode="numeric" placeholder="Nếu có" value="${t(x.pao||'')}" aria-label="Thời hạn sau mở"><select class="ro-i" data-f="dv" aria-label="Đơn vị thời hạn">${DV.map(k=>`<option${k===(x.dv||'tháng')?' selected':''}>${k}</option>`).join('')}</select></span></div></div>
 <p class="mon-can"></p><p class="mon-han"></p>
 <div class="mon-chan"><span>Áp dụng cho tất cả:</span>${tick('aH','HSD')}${tick('aM','Ngày mở và PAO')}</div></div>`).join('');
 $$('.mon-r',d).forEach((r,i)=>{veHA(r,ds[i]);veHan(r,ds[i]);veTT(r,ds[i])});if(ds.length>(M.dem||0))M.mo=M.dem===undefined&&ds.length>1?-1:ds.length-1;M.dem=ds.length;veTick();veMa();tomLai();veGon()}
// điện thoại: mỗi lúc chỉ mở 1 dòng, các dòng khác thu thành 1 dòng tóm tắt
function veGon(){const ds=M.pl();$$('.mon-r',M.el).forEach(r=>{const i=+r.dataset.i,x=ds[i],g=ds.length>1&&i!==M.mo,b=$('.mon-tom',r);r.classList.toggle('gon',g);b.setAttribute('aria-expanded',!g);
 b.innerHTML=`<b>${t(x.n)||'Chưa đặt tên'}</b><span>${x.q} · ${t(x.tc.join(', '))} · ${x.hsd?'HSD '+t(x.hsd):'chưa có HSD'}</span>`})}
// dòng mới chép HSD và PAO của dòng trước (đang tick áp dụng cho tất cả thì chép cả ngày mở), còn lại để trống
const dongMoi=x=>({n:'',q:1,tc:[TC[0]],gc:'',hsd:x?.hsd||'',pao:x?.pao||'',dv:x?.dv||'tháng',mo:''});
function themDong(){const ds=M.pl(),c=ds.at(-1),g=ds.find(x=>x.aM);ds.push({...dongMoi(c),...(g?{mo:g.mo}:{})});veDs();$$('#plDs [data-f=n]',M.el).pop().focus()}
// còn thiếu gì ở các dòng; to=true thì tô đỏ ô thiếu đầu tiên
function thieuMon(to){const ds=M.pl(),r=[],bd=(i,k,m)=>{if(!r.includes(m))r.push(m);if(to)$(`.mon-r[data-i="${i}"] [data-f=${k}]`,M.el)?.classList.add('loi')};if(!ds.length)return['phân loại'];
 ds.forEach((x,i)=>{if(M.chung&&!x.n.trim())bd(i,'n','tên phân loại');if(x.hsd&&!dmy(x.hsd))bd(i,'hsd','HSD đúng dạng ngày/tháng/năm');if(canGC(x)&&!(x.gc||'').trim())bd(i,'gc','ghi chú tình trạng của món đã dùng thử');if(x.mo&&!dmy(x.mo))bd(i,'mo','ngày mở bao bì đúng')});
 if(to)$('.loi',M.el)?.scrollIntoView({block:'center',behavior:'smooth'});return r}
// đổi qua lại với Thẻ riêng: hạn ở ô Hạn sử dụng và hạn ở từng dòng mang theo nhau
const nhanHan=(ds,h)=>{if(dmy(h))ds.forEach(x=>{if(!x.hsd)x.hsd=h})};
// ô ngày: gõ số tự thêm dấu /, bấm hình lịch để chọn
const laNgay=i=>i?.tagName==='INPUT'&&!i.disabled&&!i.closest('.noi')&&(i.dataset.ngay!==undefined||i.type==='date'||i.placeholder==='dd/mm/yyyy');
document.addEventListener('input',e=>{const i=e.target;if(!laNgay(i)||i.type==='date'||(e.inputType&&/^delete/.test(e.inputType)))return;const s=i.value.replace(/\D/g,'').slice(0,8),v=[s.slice(0,2),s.slice(2,4),s.slice(4)].filter(Boolean).join('/');if(v!==i.value)i.value=v},true);

/* ---------- menu và lịch nổi: dùng chung cho mọi ô chọn, mọi ô ngày ---------- */
let NOI=null,cham=false,NHAN='';      // NHAN: ngày giờ nhận đã chọn
const dongNoi=ve=>{if(!NOI)return;const g=NOI.goc;NOI.el.remove();NOI=null;if(ve)g.focus({preventScroll:true})};
function moNoi(goc,moc,lop,h){dongNoi();const el=document.createElement('div');el.className='noi '+lop;el.innerHTML=h;document.body.append(el);NOI={el,goc,moc};
 ['mousedown','click','pointerdown'].forEach(k=>el.addEventListener(k,e=>e.stopPropagation()));return el}
function datNoi(){const{el,moc}=NOI,r=moc.getBoundingClientRect(),w=el.offsetWidth,c=el.offsetHeight,H=innerHeight,duoi=r.bottom+4+c<=H-8||r.top-4-c<8;
 el.style.left=Math.max(8,Math.min(r.left,innerWidth-w-8))+'px';el.style.top=Math.max(8,Math.min(duoi?r.bottom+4:r.top-4-c,H-c-8))+'px'}
const bao2=o=>['input','change'].forEach(k=>o.dispatchEvent(new Event(k,{bubbles:true})));
// menu cho ô chọn
function moChon(s){const el=moNoi(s,s,'noi-ds',[...s.options].map((o,i)=>o.hidden?'':`<button type="button" role="option" data-i="${i}" aria-selected="${i===s.selectedIndex}" ${o.disabled?'disabled':''}>${t(o.text)}</button>`).join(''));el.setAttribute('role','listbox');
 el.style.minWidth=s.offsetWidth+'px';datNoi();
 el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const i=+b.dataset.i,doi=i!==s.selectedIndex;s.selectedIndex=i;dongNoi(true);if(doi)bao2(s)});
 ($('[aria-selected=true]',el)||$('button',el))?.focus({preventScroll:false})}
// lịch
const TH=['Th 2','Th 3','Th 4','Th 5','Th 6','Th 7','CN'],NG=/^(\d\d\/\d\d\/\d{4})(?: (\d\d):(\d\d))?$/;
const docNgay=g=>{if(g.tagName==='BUTTON'){const m=NG.exec(g.textContent.trim());return{d:m&&dmy(m[1]),h:m?.[2]||'00',p:m?.[3]||'00'}}return{d:g.type==='date'?dmy(g.value.split('-').reverse().join('/')):dmy(g.value)}};
function ghiNgay(g,d,h,p){if(g.tagName==='BUTTON'){NHAN=`${vn(d)} ${h}:${p}`;ghiNhan(g);return}
 g.value=d?(g.type==='date'?vn(d).split('/').reverse().join('-'):vn(d)):'';bao2(g)}
const ghiNhan=b=>{if(!NHAN)return;b=b||$$('button[aria-haspopup=dialog]',vung()).find(x=>NG.test(x.textContent.trim()));if(!b)return;const n=[...b.childNodes].find(x=>x.nodeType===3&&x.data.trim());if(n)n.data=NHAN;else{const s=[...b.querySelectorAll('*')].find(x=>!x.children.length&&NG.test(x.textContent.trim()));if(s)s.textContent=NHAN}};
function moLich(g){const gio=g.tagName==='BUTTON',v=docNgay(g),nay=new Date(),x={t:(v.d||nay).getMonth(),n:(v.d||nay).getFullYear(),thang:false};
 const el=moNoi(g,g.closest('.ro-ng,[data-slot=input-group],.dt')||g,'noi-lich'+(gio?' gio':''),'');el.setAttribute('role','dialog');el.setAttribute('aria-label','Chọn ngày');
 const ve=()=>{const c=docNgay(g),dau=new Date(x.n,x.t,1),lui=(dau.getDay()+6)%7,cd=c.d&&vn(c.d),hn=vn(nay),cot=(k,n,gt)=>`<div class="cot" data-cot="${k}" aria-label="${k==='h'?'Giờ':'Phút'}">${Array.from({length:n},(_,i)=>`<button type="button" data-${k}="${so(i)}" class="${so(i)===gt?'on':''}">${so(i)}</button>`).join('')}</div>`;
  const cuon=$$('.cot',el).map(e=>e.scrollTop);
  el.innerHTML=`<div class="lich"><div class="dau"><button type="button" data-l="-1" aria-label="Tháng trước">‹</button><button type="button" data-l="thang" aria-expanded="${x.thang}">Tháng ${x.t+1}</button><input class="nam" inputmode="numeric" maxlength="4" value="${x.n}" aria-label="Năm"><button type="button" data-l="1" aria-label="Tháng sau">›</button></div>`
   +(x.thang?`<div class="thang">${Array.from({length:12},(_,i)=>`<button type="button" data-t="${i}" class="${i===x.t?'on':''}">Th ${i+1}</button>`).join('')}</div>`
   :`<div class="ngay">${TH.map(k=>`<span>${k}</span>`).join('')}${Array.from({length:42},(_,i)=>{const d=new Date(x.n,x.t,1-lui+i),k=vn(d);return`<button type="button" data-d="${k}" aria-label="${k}" class="${[k===cd&&'on',k===hn&&'nay',d.getMonth()!==x.t&&'mo'].filter(Boolean).join(' ')}">${d.getDate()}</button>`}).join('')}</div>`)
   +`<div class="chan">${gio?'<span></span>':'<button type="button" data-l="xoa">Xoá ngày</button>'}<button type="button" data-l="nay" class="vien">Hôm nay</button></div></div>`+(gio?cot('h',24,c.h)+cot('p',60,c.p):'');
  $$('.cot',el).forEach((e,i)=>{if(cuon[i]!==undefined)e.scrollTop=cuon[i];else{const o=$('.on',e);if(o)e.scrollTop=o.offsetTop-e.offsetTop-70}})};
 NOI.ve=()=>{const c=docNgay(g).d;if(c){x.t=c.getMonth();x.n=c.getFullYear()}ve()};
 ve();datNoi();
 const chon=d=>{const c=docNgay(g);ghiNgay(g,d,c.h,c.p);if(gio)NOI?.ve();else dongNoi()};
 el.addEventListener('input',e=>{if(!e.target.matches('.nam'))return;e.stopPropagation();const n=+e.target.value;if(n>=1900&&n<=2100){x.n=n;ve();const i=$('.nam',el);i.focus();i.setSelectionRange(4,4)}});
 el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const{l,d,t:th,h,p}=b.dataset,c=docNgay(g);
  if(d)return chon(dmy(d));if(th){x.t=+th;x.thang=false;return ve()}
  if(h||p){ghiNgay(g,c.d||nay,h||c.h,p||c.p);return ve()}
  if(l==='nay')return chon(nay);if(l==='xoa'){ghiNgay(g,null);return dongNoi()}
  if(l==='thang'){x.thang=!x.thang;return ve()}
  const m=new Date(x.n,x.t+ +l,1);x.t=m.getMonth();x.n=m.getFullYear();ve()})}
// bấm vào ô ngày hoặc hình lịch là mở; trên điện thoại không bật bàn phím
const oLich=e=>{const c=e.target.closest?.('input,button,svg');if(!c||c.closest('.noi'))return null;if(laNgay(c))return c;const b=c.closest('button');if(!b||b.disabled)return null;
 if(b.matches('[data-lich]'))return b.previousElementSibling;if(b.getAttribute('aria-label')==='Chọn ngày'){const i=b.closest('[data-slot=input-group]')?.querySelector('input');return laNgay(i)?i:null}
 return b.getAttribute('aria-haspopup')==='dialog'&&NG.test(b.textContent.trim())?b:null};
document.addEventListener('pointerdown',e=>{cham=e.pointerType==='touch';if(NOI&&!NOI.el.contains(e.target)&&!NOI.moc.contains(e.target))dongNoi()},true);
document.addEventListener('mousedown',e=>{const s=e.target.closest?.('select');if(s&&!s.disabled&&!s.multiple&&!(s.size>1)){if(cham)return;e.preventDefault();if(NOI?.goc===s)return dongNoi(true);s.focus({preventScroll:true});return moChon(s)}
 const g=oLich(e);if(g&&(cham||g.type==='date'))e.preventDefault()},true);
document.addEventListener('click',e=>{const g=oLich(e);if(!g)return;e.preventDefault();e.stopImmediatePropagation();if(NOI?.goc===g){if(!laNgay(e.target))dongNoi();return}moLich(g)},true);
document.addEventListener('input',e=>{if(NOI?.goc===e.target)NOI.ve?.()});
document.addEventListener('focusin',e=>{if(NOI&&e.target!==NOI.goc&&!NOI.el.contains(e.target))dongNoi()});
document.addEventListener('keydown',e=>{const s=e.target;
 if(NOI){if(e.key==='Escape'||(e.key==='Tab'&&!NOI.el.matches('.noi-lich'))){if(e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation()}return dongNoi(true)}
  if(NOI.el.matches('.noi-ds')&&/^Arrow(Up|Down)$/.test(e.key)){e.preventDefault();const b=$$('button:not(:disabled)',NOI.el),i=b.indexOf(document.activeElement)+(e.key==='ArrowDown'?1:-1);b[Math.max(0,Math.min(b.length-1,i))].focus()}
  if(NOI.el.contains(s)){if(e.key==='Enter'&&s.matches('.nam'))e.preventDefault();e.stopPropagation()}return}
 if(s.tagName==='SELECT'&&!s.disabled&&/^( |Enter|ArrowDown|ArrowUp)$/.test(e.key)){e.preventDefault();e.stopImmediatePropagation();moChon(s)}},true);
addEventListener('scroll',e=>{if(NOI&&!(e.target instanceof Element&&NOI.el.contains(e.target))){const r=NOI.moc.getBoundingClientRect();r.bottom<0||r.top>innerHeight?dongNoi():datNoi()}},true);
addEventListener('resize',()=>{if(NOI)datNoi()});addEventListener('hashchange',()=>dongNoi());

/* ---------- nhập nhóm: dùng chung form Gắn thẻ của Thẻ riêng, chỉ khối Phân loại khác ---------- */
let cu='';                            // mã nhóm đã có, khi quét lại để nhập bổ sung
const epcMoi=()=>'E2003412000000000000B'+String(S.ro.length+1).padStart(3,'0');
const MAU={sp:['Mi giả tự nhiên (hàng mẫu)','Mây Atelier'],pl:[{n:'2mm',q:10,hsd:'31/12/2027',pao:'6',dv:'tháng'},{n:'6mm',q:6,hsd:'31/12/2027',pao:'6',dv:'tháng'},{n:'8mm',q:3,hsd:'30/06/2027',pao:'6',dv:'tháng'},{n:'8mm',q:1,tc:[TC[1]],hsd:'30/06/2027',gc:'đã mở hộp để chụp hình',mo:'01/12/2026',pao:'6',dv:'tháng'}]};
const kieu=()=>WEB&&!/\/new$/.test(trU)?'khongthe':sau.chung?'chung':'rieng';
const quet=id=>{cu=id&&roi(id)?roi(id).id:'';THE=[cu?roi(cu).epc:epcMoi()]};
const quetNhom=id=>{if(kieu()==='rieng'){A.kieu('1');nhan('Đây là thẻ của nhóm: đã chuyển sang Thẻ chung, nhập bổ sung')}quet(id)};
const dat=q=>{cu='';sau.chung=q.get('kieu')==='chung';if(!sau.chung)return;THE=[];if(q.get('ro')&&roi(q.get('ro')))quet(q.get('ro'));else if(q.get('mau')){quet('');PL=MAU.pl.map(x=>({...x}))}};
const tieuDe=()=>!THE.length?'Quét thẻ của nhóm':cu?`Nhập bổ sung vào ${roi(cu).ten} · ${cu}`:'Đang gán thông tin cho 1 nhóm mới';
const tenQuet=r=>`＋ Giả lập quét nhóm ${r.id} (đã có)`;
const baoRo=r=>`<div class="rfc"><section class="ro-bao"><p><b>Nhóm này đã có trong hệ thống: nhập bổ sung.</b> Mỗi nhóm chỉ chứa 1 sản phẩm, nhóm này là <b>${t(r.ten)}</b>. Giữ nguyên thẻ và mã món con, chỉ ghi thêm một đợt nhập mới. Hiện còn ${tong(r.kho)} món trong kho.</p>${bangMon(r,1)}</section></div>`;
// 1 nhóm chỉ chứa 1 sản phẩm: quét lại nhóm đã có thì form lấy sản phẩm của nhóm và khoá ô chọn
const spNhom=r=>dsSP().find(x=>x[1]===r.ten)||['',r.ten,''];
let khoaChay=false;
function khoaSP(){if(khoaChay||!laForm())return;const o=()=>$$('form [role=combobox]',vung())[0],r=cu&&roi(cu);if(!r){const b=o();if(b)b.disabled=false;return}
 if(tenSPChon()!==r.ten&&tr.a['@sp']){const doiSP=coSP;khoaChay=true;coSP=true;doi(tr.a['@sp'][1],'@sp');ghiSP(spNhom(r).slice(1));khoaChay=false;if(doiSP)nhan(`Nhóm này chứa ${r.ten}: đã đổi sản phẩm theo nhóm`)}
 const b=o();if(b){b.disabled=true;b.title='Mỗi nhóm chỉ chứa 1 sản phẩm, lấy theo nhóm đã quét'}kiemThe()}
function banner(){setTimeout(khoaSP,0);const V=vung();$('#roBao',V)?.remove();if(!THE.length)cu='';if(kieu()!=='chung')cu='';const kv=oKhuVuc();if(kv)kv.disabled=!!cu;
 if(!cu)return;const r=roi(cu),d=document.createElement('div');d.id='roBao';d.innerHTML=baoRo(r);$('[data-epc-list]',V).closest('form>div').after(d);
 if(kv){if(![...kv.options].some(o=>o.text===r.kv))kv.add(new Option(r.kv,r.kv));kv.selectedIndex=[...kv.options].findIndex(o=>o.text===r.kv)}}
// mã xem trước: đã có thì dùng lại, chưa có thì số kế tiếp
function maXem(ten,n,pl,ma){if(!ten)return'Chọn sản phẩm để có mã';if(!n.trim())return'';const s=dsSP().find(x=>x[1]===ten),sp=s?s[0]:ma||'SP-'+String(301+dsSP().length).padStart(4,'0'),d=S.ma[sp]||[],k=d.findIndex(x=>bo(x)===bo(n));if(k>=0)return`${sp}-${so(k+1)} · mã đã có`;
 const moi=[];pl.forEach(x=>{if(!d.some(y=>bo(y)===bo(x.n))&&!moi.includes(bo(x.n)))moi.push(bo(x.n))});return`${sp}-${so(d.length+moi.indexOf(bo(n))+1)} · mã mới`}
// f: {epc, sp (tên), hieu, kv, ngay, pl:[{n,q,tc,gc,hsd,mo,pao,dv}]}
function nhap(f){const daCo=roi(f.epc);if(daCo&&daCo.ten!==f.sp)return nhan(`Mỗi nhóm chỉ chứa 1 sản phẩm. Nhóm này là ${daCo.ten}`);let s=dsSP().find(x=>x[1]===f.sp);if(!s){s=[f.ma||'SP-'+String(301+dsSP().length).padStart(4,'0'),f.sp,f.hieu||''];(S.sp??=[]).push(s)}
 const co=roi(f.epc),r=co||moiRo({epc:f.epc,ten:f.sp,nh:f.nh,kv:f.kv});
 const n=nhapRo(r,{ngay:f.ngay||homnay(),sp:[{sp:s[0],pl:gop(f.pl)}]});cu='';tab='mon';xong('/ro/'+r.id,`Đã nhập ${n} món vào ${r.ten}${co?' (nhập bổ sung)':''}. Vẫn chỉ 1 thẻ RFID.`)}

/* ---------- chọn món trong nhóm, gắn vào các trang xuất có sẵn của hệ thống ---------- */
let P=null;                          // {l, ro}
const dongLay=r=>{const o={};r.kho.filter(x=>x.nhan!==CHO).forEach(x=>{const k=kTT(x);(o[x.it+'|'+k]??={it:x.it,tt:x.tt,k,ten:tenTT(x),gc:x.gc||'',c:0}).c+=x.q});
 return Object.values(o).sort((a,b)=>a.it.localeCompare(b.it)||(b.k===TT[0])-(a.k===TT[0])||TT.indexOf(a.tt)-TT.indexOf(b.tt)||a.k.localeCompare(b.k))};
const dongChon=()=>{const r=P&&P.ro&&roi(P.ro);if(!r)return[];return dongLay(r).map(x=>({it:x.it,tt:x.tt,tc:x.ten,gc:x.gc,k:x.k,q:Q[x.it+'|'+x.k]||0})).filter(x=>x.q)};
// thẻ riêng trong phiếu mượn, vận chuyển: tra ở danh sách Đơn vị, chỉ nhận đơn vị đang trong kho
const coLe=()=>P&&/^(muon|vc)$/.test(P.l);
function khoLe(){if(khoLe.v!==vai){const b=document.createElement('div'),u=goc()+dsDonVi();b.innerHTML=R.trang[u]?doc(R.trang[u].m):'';const th=$$('thead th',b).map(chu),i=th.findIndex(x=>/^Thương hiệu/.test(x));khoLe.v=vai;
 khoLe.d=$$('tbody tr',b).map(x=>({epc:$$('.font-mono,a,span',x).map(chu).find(y=>/^[0-9A-F]{24}$/i.test(y)),ten:chu($('.font-semibold,.font-medium,a',x)),hieu:chu(x.cells[i]),tt:$$('[data-slot=badge],span',x).map(chu).find(y=>/^(Trong kho|Đang |Đã rời kho|Đã tiêu hủy|Thất lạc|Tại studio)/.test(y))||''})).filter(x=>x.epc)}
 const dung=docPhieu().moi.filter(d=>!/trả|từ chối|huỷ/i.test(d.tt)).flatMap(d=>d.dvs||[d]).map(x=>x.epc);return khoLe.d.map(x=>dung.includes(x.epc)?{...x,tt:'Đang ở phiếu khác'}:x)}
const traLe=v=>{const e=v.trim().toUpperCase(),x=khoLe().find(y=>y.epc.toUpperCase()===e);return!x?{loi:'Không tìm thấy thẻ '+e}:x.tt!=='Trong kho'?{loi:`Thẻ …${e.slice(-4)}: ${x.tt.toLowerCase()}, chưa xuất được`}:x};
const leKe=ten=>khoLe().find(x=>x.tt==='Trong kho'&&(!ten||x.ten===ten)&&!(P?.le||[]).some(y=>y.epc===x.epc))?.epc||'';
function themLe(v){if(P.ro)return nhan('Phiếu đang chọn món trong nhóm. Bỏ nhóm ra rồi mới quét thẻ riêng');const x=traLe(v);if(x.loi)return nhan(x.loi);if(P.le.some(y=>y.epc===x.epc))return nhan('Thẻ này đã có trong phiếu');P.le.push({epc:x.epc,ten:x.ten,hieu:x.hieu});chonMon();tomXuat()}
function chonSP(ten,hieu){if(!coLe())return;if(P.ro)return nhan('Phiếu đang chọn món trong nhóm. Bỏ nhóm ra rồi mới chọn sản phẩm');P.le.push({epc:'',ten,hieu});chonMon();tomXuat()}
function hoi(td,ten,ok,cb,gia){D={};hoi.cb=cb;hoi.ten=ten;hoi.gia=gia;hop(`<h2>${t(td)}</h2>${f1(ten,o1('D.hoi',''),1)}${gia?nut('giahoi','＋ Giả lập quét thẻ riêng'):''}<div class="ro-cuoi">${nut('dong','Đóng')}${nut('okhoi',ok,'p')}</div>`)}
const tenNguoi=()=>{const c=$$('[role=combobox]',vung()).find(x=>!x.closest('.rfc')),[loai='',sdt='']=(c?.dataset.phu||'').split(' · ');return{loai,sdt}};
function guiLe(){const V=vung(),i=$$('input',V).filter(x=>!x.closest('.rfc')),h=i.find(x=>x.placeholder==='dd/mm/yyyy')?.value||'',m=dmy(h),gc=i.find(x=>/Mục đích/.test(chu(x.closest('[data-slot=field]'))))?.value||'',t0=gio(),ds=P.le.map((x,j)=>({moi:1,doi:1,l:'muon',khoa:'moi-'+Date.now()+'-'+j,tt:'chờ duyệt',...x,nguoi:noiNhan(),...tenNguoi(),gc,yc:t0+' bởi '+toi(),han:m?`00:00 ${m.getDate()} thg ${m.getMonth()+1}`:'',ls:[{v:'Yêu cầu mượn',ai:toi(),t:t0}]}));
 ds.forEach(luuPhieu);P=null;ds.length>1?di2(dsPhieu('muon')):moPhieu(ds[0]);setTimeout(()=>nhan(`Đã gửi yêu cầu mượn ${ds.length} đơn vị`),250)}
// nút Tạo phiếu trong hộp Phiếu vận chuyển của hệ thống
function taoVC(L){const o=n=>{const f=$$('[data-slot=field]',L).filter(x=>chu($('label',x)).replace(/\*$/,'')===n).pop(),e=f&&$('input,textarea,select',f);return e?(e.tagName==='SELECT'?e.options[e.selectedIndex].text:e.value).trim():''},nn=o('Tên người nhận');if(!nn)return nhan('Còn thiếu: tên người nhận');
 const lydo=o('Lý do'),r=P.ro&&roi(P.ro);if(r){const d=dongChon(),p=taoPhieu('vc',r,d,{noi:nn,gc:lydo});dong();return xong('/ro/phieu/'+p.id,`Đã tạo phiếu ${p.id}, ${tong(d)} món`)}
 const b=document.createElement('div');b.innerHTML=doc(R.trang[goc()+dsPhieu('vc')].m);const so2=Math.max(0,...[...chu(b).matchAll(/PX-(\d{4})/g)].map(x=>+x[1]),...docPhieu().moi.filter(x=>x.l==='vc').map(x=>+x.khoa.slice(3)))+1,dv=o('Đơn vị vận chuyển'),t0=gio();
 const d={moi:1,doi:1,l:'vc',khoa:'PX-'+String(so2).padStart(4,'0'),tt:'Đang chuẩn bị',lydo,nhan:nn,sdt:o('Số điện thoại'),dvvc:/Không chọn/.test(dv)?'':dv,mavd:o('Mã vận đơn'),gc:o('Ghi chú'),ai:toi(),tao:t0,dvs:P.le,ls:[{v:'Tạo phiếu',ai:toi(),t:t0},{v:'Thêm đơn vị',ai:toi(),t:t0,p:P.le.map(x=>x.epc||x.ten).join(', ')}]};
 luuPhieu(d);P=null;dong();moPhieu(d);setTimeout(()=>nhan(`Đã tạo phiếu ${d.khoa}, ${d.dvs.length} đơn vị`),250)}
function chonMon(){const e=$('#roChon');if(!e)return;const r=P.ro&&roi(P.ro);
 if(!r&&coLe()&&P.le.length){e.innerHTML=`<div class="rfc ro-kh">${P.le.map((x,i)=>`<div class="ro-le">${anhNho(null,'rounded-md bg-muted size-10')}<span><b>${t(x.ten)}</b><small>${x.epc||'Chọn theo sản phẩm, chưa có thẻ'}</small></span><button type="button" class="ro-x" data-ro="bole|${i}" aria-label="Bỏ ra" title="Bỏ ra">×</button></div>`).join('')}<div class="ro-nut">${nut('gialeq','＋ Giả lập quét thẻ riêng')}</div></div>`;return}
 if(!r){e.innerHTML=`<div class="rfc ro-trong">${SONG}<p><b>Quét thẻ riêng hoặc quét thẻ nhóm</b></p><p class="ro-g">Quét thẻ nhóm thì hiện danh sách món bên trong để chọn số lượng.</p><div class="ro-nut g">${coLe()?nut('gialeq','＋ Giả lập quét thẻ riêng'):''}${S.ro.slice(0,3).map(x=>nut('quetchon|'+x.id,`＋ Giả lập quét ${coLe()?'nhóm ':''}${t(x.ten)}`)).join('')}</div><div class="ro-tim">${o1('timmon','','Không nhớ món ở nhóm nào? Gõ tên món','autocomplete="off"')}<div id="roTim"></div></div></div>`;return}
 const d=dongLay(r);
 e.innerHTML=`<div class="rfc ro-kh"><header class="ro-dau"><div><h2>${t(r.ten)} · ${r.id}</h2><p>${r.epc} · còn ${tong(r.kho)} món</p></div><button type="button" class="ro-x" data-ro="bochon" title="Bỏ nhóm này">×</button></header>
 <div class="ro-cuon"><table class="ro-t ro-gop"><thead><tr><th>Món con</th><th>Tình trạng</th><th class="n">Còn</th><th>Lấy ra</th></tr></thead><tbody>${d.map((x,i)=>`<tr${d[i-1]?.it===x.it?'':' class="dau"'}>${d[i-1]?.it===x.it?'':`<td class="ten" rowspan="${d.filter(y=>y.it===x.it).length}"><b>${t(tenMon(r,x.it))}</b><small>${x.it}</small></td>`}<td class="tt"><span>${t(x.ten)}${x.gc?`<small>${t(x.gc)}</small>`:''}</span></td><td class="n" data-l="Còn">${x.c}</td><td data-l="Lấy ra">${dem(x.it+'|'+x.k,x.c)}</td></tr>`).join('')||'<tr><td colspan="4">Nhóm này đang trống.</td></tr>'}</tbody></table></div></div>`;sauDem=tomXuat;tomXuat()}
const nutGui=()=>$$('button',vung()).filter(b=>!b.closest('.rfc')).find(b=>b.dataset.goc||b.dataset.ro==='gui'||/^(Mang ra \d|Gửi yêu cầu|Tạo phiếu vận chuyển|Xuất \d)/.test(chu(b)));
function noiNhan(){const V=vung();if(P.l==='vc')return'?';if(P.l==='xk'){const s=$('select',V);return s&&s.selectedIndex>0?s.options[s.selectedIndex].text:''}
 const c=$$('[role=combobox]',V).filter(x=>!x.closest('.rfc'))[0],x=chu(c);return/^(Chọn|Tìm|Gõ)/.test(x)?'':STU.find(y=>P.l==='studio'&&x.startsWith(y))||x}
function tomXuat(){if(!P||!$('#roChon'))return;const r=P.ro&&roi(P.ro),b=nutGui();if(!b)return;b.dataset.goc??=chu(b);
 const gc=b.parentElement&&$$('span',b.parentElement).find(x=>/^(Còn thiếu|Sẵn sàng)/.test(chu(x)));
 if(!r&&coLe()){const n=P.le.length,sp=new Set(P.le.map(x=>x.ten)).size,th=[];if(P.l==='muon'){if(!noiNhan())th.push('người mượn');if(!n)th.push('ít nhất một đơn vị');b.dataset.ro='guile';b.disabled=th.length>0;const ten=`Gửi yêu cầu ${n} đơn vị`;if(chu(b)!==ten)b.textContent=ten;if(gc)gc.textContent=th.length?'Còn thiếu: '+th.join(', '):'Sẵn sàng'}
  else{delete b.dataset.ro;const ten=n?`Tạo phiếu ${n} đơn vị`:b.dataset.goc;if(chu(b)!==ten)b.textContent=ten}
  $$('[data-slot=card-title],p',vung()).filter(x=>!x.closest('.rfc')).forEach(x=>{const c=chu(x);if(/^Đã quét \(/.test(c))x.textContent=`Đã quét (${n})`;else if(/^\d+ sản phẩm · \d+ (đơn vị|món)/.test(c))x.textContent=`${sp} sản phẩm · ${n} đơn vị (tối đa 200)`;else if(/^\d+ (đơn vị|món) · \d+ sản phẩm$/.test(c))x.textContent=`${n} đơn vị · ${sp} sản phẩm`});return}
 if(!r){if(b.dataset.ro){delete b.dataset.ro;b.lastChild.textContent=b.dataset.goc;b.disabled=P.l!=='vc'}return}
 const n=tong(dongChon()),noi=noiNhan(),th=[];if(!noi)th.push({studio:'vị trí studio',muon:'người mượn',xk:'lý do'}[P.l]);if(!n)th.push('số lượng món');
 if(P.l==='vc')delete b.dataset.ro;else b.dataset.ro='gui';b.disabled=th.length>0;const ten={studio:`Mang ra ${n} món`,muon:`Gửi yêu cầu ${n} món`,vc:`Tạo phiếu ${n} món`,xk:`Xuất ${n} món`}[P.l];if(chu(b)!==ten)b.textContent=ten;if(gc)gc.textContent=th.length?'Còn thiếu: '+th.join(', '):'Sẵn sàng';
 $$('h3,[data-slot=card-title],p',vung()).filter(x=>!x.closest('.rfc')).forEach(x=>{const c=chu(x);if(/^\d+ đơn vị sẽ mang ra|^\d+ món sẽ mang ra/.test(c))x.textContent=`${n} món sẽ mang ra`;else if(/^Đơn vị cần xuất|^Món cần xuất/.test(c))x.textContent=`Món cần xuất (${n})`;else if(/^Đã quét \(/.test(c))x.textContent='Đã quét (1 nhóm)';else if(/^\d+ sản phẩm · \d+ (đơn vị|món)/.test(c))x.textContent=`1 sản phẩm · ${n} món (tối đa 200)`;else if(/^\d+ (đơn vị|món) · \d+ sản phẩm$/.test(c))x.textContent=`${n} món · 1 sản phẩm`})}

/* ---------- chèn vào trang có sẵn ---------- */
const cho=(html,mocCuoi,truoc)=>{const d=document.createElement('div');d.className='ro-chen';d.innerHTML=html;mocCuoi.parentElement.insertBefore(d,truoc?mocCuoi:mocCuoi.nextSibling);return d};
const la=(re,r=vung())=>$$('*',r).find(e=>!e.children.length&&re.test(e.textContent.trim()));
// thêm dòng vào bảng của hệ thống theo tên cột
function hang(tb,o,mo_){const th=[...tb.tHead.rows[0].cells],b=tb.tBodies[0],m=[...b.rows].find(x=>x.cells.length===th.length&&!x.matches('.ro-hang')),r=document.createElement('tr');r.className=(m?m.className:'border-b transition-colors hover:bg-muted/50 group/row border-line-table cursor-pointer')+' ro-hang';if(mo_)r.dataset.ro=mo_;
 th.forEach((h,i)=>{const d=document.createElement('td');d.className=m?m.cells[i].className:'p-2 align-middle whitespace-nowrap px-3.5 py-3 text-body';const k=Object.keys(o).find(k=>k&&chu(h).startsWith(k));d.innerHTML=k?o[k]:(chu(h)&&i?'–':'');r.append(d)});
 const g=tb.parentElement.parentElement;$$('p,td,div',g).filter(x=>!x.children.length&&/^(Không có|Chưa có)/.test(chu(x))).forEach(x=>{const y=x.closest('tr')||x.closest('.border-dashed')||x,q=y.parentElement;y.remove();if(q&&q.tagName==='DIV'&&!q.childElementCount&&!chu(q))q.remove()});$$('footer *',g).filter(x=>!x.children.length&&/· tổng \d+$/.test(chu(x))).forEach(x=>x.textContent=x.textContent.replace(/\d+$/,n=>+n+1));b.insertBefore(r,$$('.ro-hang',b).pop()?.nextSibling||b.firstChild);return r}
const anhNho=(r,c='rounded-md bg-muted size-12')=>`<div class="flex shrink-0 items-center justify-center overflow-hidden ${c}">${r&&anhDau(r)?`<img src="${t(anhDau(r))}" alt="" class="size-full object-cover">`:ANH0.replace('size-6','size-5')}</div>`;
const phu=x=>`<div class="text-caption text-muted-foreground">${x}</div>`;
const hieuNhom=r=>t(hieu(r.ten2[mon(r)[0]]?.sp)||'');
const maThe=r=>`<span class="font-mono break-all text-link">${r.epc}</span>`;
const HINH={ra:'M4.22 11.78a.75.75 0 0 1 0-1.06L9.44 5.5H5.75a.75.75 0 0 1 0-1.5h5.5a.75.75 0 0 1 .75.75v5.5a.75.75 0 0 1-1.5 0V6.56l-5.22 5.22a.75.75 0 0 1-1.06 0Z',ve:'M11.78 4.22a.75.75 0 0 1 0 1.06L6.56 10.5h3.69a.75.75 0 0 1 0 1.5h-5.5a.75.75 0 0 1-.75-.75v-5.5a.75.75 0 0 1 1.5 0v3.69l5.22-5.22a.75.75 0 0 1 1.06 0Z',cho:'M1 8a7 7 0 1 1 14 0A7 7 0 0 1 1 8Zm7.75-4.25a.75.75 0 0 0-1.5 0V8c0 .414.336.75.75.75h3.25a.75.75 0 0 0 0-1.5h-2.5v-3.5Z'};
const nhanHT=(tone,h,x)=>`<span data-slot="badge" data-variant="badge" data-tone="${tone}" class="inline-flex w-fit shrink-0 items-center justify-center gap-1 overflow-hidden rounded-full border px-2 py-0.5 text-xs font-medium whitespace-nowrap border-transparent bg-tone-soft text-tone">${h?`<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true" class="size-3.5"><path fill-rule="evenodd" clip-rule="evenodd" d="${HINH[h]}"/></svg>`:''}${x}</span>`;
const BUT='<div class="flex justify-end gap-1 ro-mui"><button type="button" style="color:#15181b" class="inline-flex size-control shrink-0 items-center justify-center rounded-lg hover:bg-accent" aria-label="Sửa vị trí, hạn và ghi chú" title="Sửa vị trí, hạn và ghi chú"><svg viewBox="0 0 20 20" fill="currentColor" aria-hidden="true" class="size-4"><path d="m5.433 13.917 1.262-3.155A4 4 0 0 1 7.58 9.42l6.92-6.918a2.121 2.121 0 0 1 3 3l-6.92 6.918c-.383.383-.84.685-1.343.886l-3.154 1.262a.5.5 0 0 1-.65-.65Z"/><path d="M3.5 5.75c0-.69.56-1.25 1.25-1.25H10A.75.75 0 0 0 10 3H4.75A2.75 2.75 0 0 0 2 5.75v9.5A2.75 2.75 0 0 0 4.75 18h9.5A2.75 2.75 0 0 0 17 15.25V10a.75.75 0 0 0-1.5 0v5.25c0 .69-.56 1.25-1.25 1.25h-9.5c-.69 0-1.25-.56-1.25-1.25v-9.5Z"/></svg></button></div>';
// ô tick đầu dòng: lấy đúng ô của bảng đang xem
function ganTich(tb,ten){const d=$$('.ro-hang:not([data-tich])',tb).pop(),c=$('tbody tr:not(.ro-hang) [data-slot=checkbox]',tb)||$('thead [data-slot=checkbox]',tb);if(!d)return;d.dataset.tich=1;if(!c)return;const k=c.cloneNode(false);k.disabled=false;k.setAttribute('data-k','checkbox|Chọn #|');k.setAttribute('aria-checked','false');k.setAttribute('data-state','unchecked');k.setAttribute('aria-label','Chọn '+ten);d.cells[0].replaceChildren(k)}
// phiếu của nhóm nằm ở tab nào
const oTab=(p,k)=>!k||k==='all'||(p.cbi?k==='preparing':p.cho?k==='requested':p.con.length?/^(open|active|in_transit)$/.test(k):k==='returned');
// nghiệp vụ trong nhật ký: tên và màu như hệ thống
const NVU={'Xuất studio':'Đi live studio','Khoản mượn':'Cho mượn','Vận chuyển':'Gửi vận chuyển'};
const nhanNV=x=>`<span class="rounded-pill px-2.5 py-1 text-caption font-medium whitespace-nowrap ${x==='Nhập mới'?'bg-ov-ink text-ov-white':x==='Nhập lại kho'?'bg-ov-chip text-ov-ink-2':/^(Thất lạc|Tiêu hủy)/.test(x)?'bg-ov-crit-bg text-ov-crit':'bg-ov-y-light text-ov-ink'}">${t(NVU[x]||x)}</span>`;
const cong=(e,n)=>{if(e)e.textContent=+e.textContent.replace(/\D/g,'')+n};

// đổi sang / từ Không thẻ là trang khác nên chụp lại những gì đã nhập rồi điền lại
let GIU=null;
const oCoNhan=()=>$$('main [data-slot=field]',root).filter(f=>!f.closest('#pl')).map(f=>[chu($('label',f)).replace(/\s*\*$/,''),$('input:not([type=file]),textarea,select',f)]).filter(([n,e])=>n&&e&&!/^(Số lượng|Sản phẩm)$/.test(n));
const oTich=()=>$$('[role=checkbox]:not([data-slot=checkbox]),[role=radio]',vung()).filter(e=>!e.closest('.rfc'));
const chup=()=>({sp:coSP?[ddSP('Tên sản phẩm'),ddSP('Thương hiệu')]:null,pl:PL,o:oCoNhan().map(([n,e])=>[n,e.tagName==='SELECT'?e.options[e.selectedIndex]?.text||'':e.value]),tich:oTich().filter(e=>e.getAttribute('aria-checked')==='true').map(chu)});
function traLai(){const g=GIU;GIU=null;if(g.sp&&tr.a['@sp']){coSP=true;doi(tr.a['@sp'][1],'@sp');ghiSP(g.sp)}
 PL=g.pl.map(x=>({...x}));
 const m=Object.fromEntries(g.o);oCoNhan().forEach(([n,e])=>{const v=m[n];if(!v)return;if(e.tagName!=='SELECT'){e.value=v;return}let i=[...e.options].findIndex(o=>o.text===v);if(i<0&&/^Khu vực/.test(n)){e.add(new Option(v,v));i=e.options.length-1}if(i>=0)e.selectedIndex=i});
 oTich().filter(e=>(e.getAttribute('aria-checked')==='true')!==g.tich.includes(chu(e))).forEach(oChon);khungPL();kiemThe()}

function sau(u,q){
 if(!WEB)return;const V=vung();if(q){P=null;if(q.get('canh'))canh(q.get('canh'))}
 const coRo=q&&q.get('ro');
 if(/\/(waiting|tags)\/(new|untagged)$/.test(u)){const f=$('form',V);if(!f)return;
  // 1 form dùng chung, 3 nút chọn cách gán thẻ; phần khác nhau chỉ là thẻ, Phân loại và Tình trạng
  const k=kieu(),c=k==='chung',d=cho(`<div class="rfc ro-kieu" role="radiogroup" aria-label="Cách gán thẻ">${nutKieu(k,(m,a)=>`data-ro="kieu|${a}"`)}</div>`,f,true);
  // icon trên dải đen giống icon của nút đang chọn
  const bi=$$('.size-12 svg',V).find(s=>s.parentElement.classList.contains('bg-sidebar-primary'));if(bi){bi.innerHTML=hinhKieu(k);bi.setAttribute('stroke-width','1.8');bi.setAttribute('stroke-linecap','round');bi.setAttribute('stroke-linejoin','round')}
  if(q&&!GIU)NHAN='';ghiNhan();if(q&&GIU)traLai();
  d.style.marginBottom='0';if(q&&c&&q.get('mau')&&tr.a['@sp']){coSP=true;doi(tr.a['@sp'][1],'@sp');ghiSP(MAU.sp);const kv=oKhuVuc();if(kv)kv.selectedIndex=1;kiemThe()}return}
 if(/\/search$/.test(u)){const o=$$('input,textarea',V).filter(i=>/^EPC/.test(i.ariaLabel||'')),the_=$$('main>div',root).filter(x=>/EPC/.test(chu(x)))[1];
  sau.tra=coRo||(q?'':sau.tra);const r=sau.tra&&roi(sau.tra);
  if(the_){if(r)setTimeout(()=>o.forEach(i=>{i.value=r.epc;i.setAttribute('value',r.epc)}),0);
   const d=cho(r?`<div class="rfc"><section class="ro-the"><header class="ro-dau"><div class="ro-ot"><span class="ro-ic">${RO_SVG}</span><span><b>${t(r.ten)} · ${r.id}</b><small>Thẻ chung · ${t(r.kv)}</small></span></div>${trangThai(r)}</header><p class="ro-g">Thẻ này là của một nhóm. Bên trong có ${mon(r).length} món con:</p>${bangMon(r)}<div class="ro-nut">${nut('di|/ro/'+r.id,'Xem chi tiết nhóm','p')}${nut('moxuat|studio|'+r.id,'Xuất studio')}${nut('nhapthem|'+r.id,'Nhập bổ sung')}</div></section></div>`
    :`<div class="rfc ro-nut">${S.ro.slice(0,3).map(x=>nut('tra|'+x.id,`＋ Giả lập quét ${t(x.ten)} · ${x.id}`)).join('')}</div>`,the_);d.style.marginTop='16px';
   if(r){let s=d.nextElementSibling;while(s){s.style.display='none';s=s.nextElementSibling}}}return}
 const l=/\/studio-checkouts\/new$/.test(u)?'studio':/\/(loans|requests)\/new$/.test(u)?'muon':/\/shipments\/new$/.test(u)?'vc':/\/quick-export$/.test(u)?'xk':'';
 if(l){const e=la(/^(Chưa có đơn vị nào|Không còn đơn vị nào)/)||la(/^Quét thẻ để bắt đầu/)?.parentElement;if(!e)return;
  if(!P||P.l!==l){Q={};P={l,le:[],ro:coRo&&roi(coRo)?roi(coRo).id:''}}
  if(q&&q.get('lay'))Q['SP-0301-02|'+TT[0]]=+q.get('lay');
  const d=cho('<div id="roChon"></div>',e);e.style.display='none';chonMon();setTimeout(tomXuat,0);return}
 if(/\/(units|tags)$/.test(u)){// nhập hàng không thẻ nằm trong form Gắn thẻ (nút Không thẻ) nên trang Đơn vị chỉ còn nút Gắn thẻ
  $$('a,button',V).filter(e=>/^Nhập hàng không thẻ$/.test(chu(e))).forEach(e=>e.remove());const tb=$('table',V);if(!tb)return;
  // 4 tab: Tất cả, Thẻ riêng (hệ thống gọi là Có thẻ), Thẻ chung (nhóm), Không thẻ; mỗi dòng chỉ thuộc một tab
  const loc=x=>$$('button,[role=tab],[role=radio],a',V).find(e=>new RegExp('^'+x+'\\s*\\d+$').test(chu(e))),dang=e=>e&&(/^(true|on|active|checked|page)$/.test(e.getAttribute('aria-pressed')||e.getAttribute('aria-selected')||e.getAttribute('aria-checked')||e.getAttribute('aria-current')||'')||/^(on|active|checked)$/.test(e.dataset.state||''));
  const nC=loc('Có thẻ'),eT=loc('Tất cả');if(eT)cong($('span',eT),S.ro.length);
  S.ro.forEach(r=>{const m=dongCung(tb,r.ten)[0]||{},co=k=>m[k]||GACH;
   hang(tb,{'Sản phẩm':oNhom(r),'Mục đích sử dụng':nhanMuc(r),'Trạng thái':ttNhom(r),'Kho':'Kho Lucky','PIC chính':'LUCKY','PIC phụ':nhan1(r.ls.at(-1).ai),'Mã vận đơn':t(r.nh?.vd)||GACH,'Tên shop':co('Tên shop'),'Shop ID':co('Shop ID'),'Item ID':co('Item ID'),'Ngành':co('Ngành'),'Phân loại':mon(r).map(i=>t(tenMon(r,i))).join(', '),'Thương hiệu':[...new Set(mon(r).map(i=>hieu(r.ten2[i].sp)))].join(', '),'Đơn vị':`<b>${tong(r.kho)} món</b>`,'HSD':hanNhom(r)||GACH,'Ghi chú tình trạng':`${tong(r.kho,x=>x.tt===TT[0])} nguyên seal, ${tong(r.kho,x=>x.tt===TT[1])} đã dùng`,'Người gán':t(r.ls.at(-1).ai),'Ghi chú':t(r.nh?.gc)||GACH,'Thao tác':'<span class="rfc ro-mui">›</span>'},'di|/ro/'+r.id); ganTich(tb,r.epc)});
  if(nC)tabLoc(V,tb,nC,[eT,nC,loc('Không thẻ')],dang);
  if(nC&&tabLoc.muon){const m=tabLoc.muon;tabLoc.muon='';if(m==='chung'){tabLoc.chung=true;tabLoc.ve()}else setTimeout(()=>(m==='Có thẻ'?nC:loc(m))?.click(),0)}
  const h=$('h1',V)?.parentElement,c=h&&$$('p,span',h).find(x=>/thẻ đã gán|\d+ thẻ/.test(chu(x)));if(c&&!/trong nhóm/.test(c.textContent))c.textContent+=` · ${S.ro.reduce((a,r)=>a+tong(r.kho),0)} món trong ${S.ro.length} nhóm`;return}
 if(/\/audit$/.test(u)){const tb=$('table',V);if(tb)nhatKy().forEach(({r,x,n},i)=>hang(tb,{'Thời gian':`<b style="font-weight:400">${x.t}</b><br><small>${x.den===KHO?'vào kho':x.tu===KHO?'ra kho':'tồn không đổi'}</small>`,'Người':`<b style="font-weight:500">${t(x.ai)}</b>`,'Nội dung':`<div class="rfc"><b style="font-weight:500">Nhóm thẻ chung · ${x.nv}</b><small>${t(r.ten)} · ${r.id}</small></div>`,'Yêu cầu':`<div class="rfc"><details class="ro-dt"${i?'':' open'}><summary>${n} món: ${t(x.tu)} → ${t(x.den)}</summary>${bangCt(r,x)}</details></div>`}));return}
 const dl=Object.keys(LOAI).find(k=>new RegExp('/'+LOAI[k][2]+'$').test(u));
 if(dl){if(dl!=='studio'&&$('table',V))themPhieu(dl,$('table',V));const tb=$('table',V),k=($('[role=tab][aria-selected=true]',V)?.id.match(/trigger-(\w+)$/)||[])[1];if(tb)S.px.filter(p=>p.l===dl&&oTab(p,k)).forEach(p=>{const r=roi(p.ro),ds=p.con.length?p.con:p.yc,sl=Object.entries(ds.reduce((o,y)=>(o[y.it]=(o[y.it]||0)+y.q,o),{})).map(([i,q])=>`${q} ${t(tenMon(r,i))}`).join(', '),anh=anhNho(r),gio2=`<div><div class="tabular-nums">${p.t}</div>${phu(t(p.ai))}</div>`,gc=p.gc?t(p.gc):GACH;
   const tt=dl==='studio'?(p.con.length?nhanHT('state-at_studio','','Đang ở studio'):nhanHT('success','','Đã mang về')):dl==='muon'?(p.cho?nhanHT('warn','cho','chờ duyệt'):p.con.length?nhanHT('success','ra','đang mượn'):nhanHT('neutral','ve','đã trả')):p.cbi?nhanHT('warn','cho','Đang chuẩn bị'):p.con.length?nhanHT('warn','ra','Đang giao'):nhanHT('neutral','ve','Hoàn về');
   const viTri=[...new Set(p.con.length?p.con.map(x=>x.noi):[p.noi])].map(x=>`<span class="inline-flex items-center rounded-pill bg-foreground px-2 py-0.5 text-caption font-medium whitespace-nowrap text-background">${t(x)}</span>`).join(' ');
   const o=dl==='studio'?{'Sản phẩm':`<div class="flex w-xs max-w-xs min-w-0 items-center gap-3">${anh}<div class="min-w-0"><div class="truncate">${t(r.ten)}</div>${phu(hieuNhom(r))}</div></div>`,'PIC':'LUCKY','Đơn vị':`<div class="grid gap-1">${maThe(r)}${phu(sl)}</div>`,'Vị trí':viTri,'Ra từ':gio2,'Hạn':`<span class="tabular-nums">${p.han?t(p.han):'Không hạn'}</span>`,'Trạng thái':tt,'Ghi chú':`<span class="text-muted-foreground">${gc}</span>`}
    :dl==='muon'?{'Sản phẩm':`<div class="flex min-w-56 max-w-md items-start gap-3 whitespace-normal">${anh}<div class="min-w-0"><div class="line-clamp-2 text-small"><span class="font-semibold">${t(r.ten)}</span><span class="text-muted-foreground"> · ${hieuNhom(r)}</span></div><div class="mt-0.5 text-caption tabular-nums">${maThe(r)}</div>${phu(sl)}</div></div>`,'Trạng thái':tt,'Người mượn':`<div>${t(p.noi)}<div class="max-w-56 whitespace-normal text-xs text-muted-foreground">${t([p.loai,p.gc].filter(Boolean).join(' · '))}</div></div>`,'Tạo lúc':`<span class="text-sm tabular-nums">${p.t}</span>`,'Hạn trả':`<span class="text-sm">${p.han?t(p.han):GACH}</span>`,'Người duyệt':p.cho?GACH:`<span class="text-sm">${t(p.ai)}</span>`}
    :{'Mã':`<span class="font-mono font-medium tabular-nums">${p.id}</span>`,'Lý do':gc,'Người nhận':`<div class="grid min-w-0"><span class="truncate">${t(p.noi)}</span></div>`,'Đơn vị':`<div class="flex items-center gap-3">${anh}<div class="grid"><span>${tong(ds)} món</span>${phu(sl)}</div></div>`,'Vận chuyển':GACH,'Trạng thái':tt,'Tạo lúc':`<div class="grid"><span>${p.t}</span>${phu(t(p.ai))}</div>`};
   const d=hang(tb,o,'di|/ro/phieu/'+p.id);d.cells[d.cells.length-1].innerHTML=dl==='studio'?BUT:'';ganTich(tb,dl==='vc'?p.id:r.epc)});return}
 const k=S.ro.reduce((a,r)=>a+tong(r.kho),0),n=S.ro.reduce((a,r)=>a+tong(ngoai(r)),0),mat=S.ro.reduce((a,r)=>a+r.mat,0),cg=x=>S.ro.reduce((a,r)=>a+r[x],0);
 // Sản phẩm: số đếm cộng thêm món trong nhóm; danh sách thẻ có thêm dòng của nhóm
 if(/\/samples$/.test(u)){const tb=$('table',V);if(!tb)return;const th=[...tb.tHead.rows[0].cells].map(chu),a=th.indexOf('Số đơn vị'),b=th.indexOf('Tồn kho');
  [...tb.tBodies[0].rows].forEach(x=>{const g=S.ro.filter(r=>x.cells.length===th.length&&r.ten===chu(x.querySelector('.font-semibold')));g.forEach(r=>[[a,tong(r.kho)+tong(ngoai(r))],[b,tong(r.kho)]].forEach(([i,n])=>{const o=x.cells[i],e=o&&($$('*',o).filter(y=>!y.children.length&&/^\d+$/.test(chu(y))).pop()||o);cong(e,n)}))});return}
 if(/\/samples\/[^/]+$/.test(u)){const ten=$$('h1,h2',V).map(chu),g=S.ro.filter(r=>ten.includes(r.ten)),tb=$$('table',V).find(x=>/Mã EPC/.test(chu(x.tHead)));if(!g.length||!tb)return;
  const so=e=>{if(e)e.textContent=e.textContent.replace(/\d+/,n=>+n+g.length)};so(la(/^\d+ thẻ$/));so(la(/^\d+ thẻ đang gắn/));
  const tk=$$('*',tb.closest('section')||V).find(e=>/^Tồn kho: \d+$/.test(chu(e))),o=tk&&($$('*',tk).filter(y=>!y.children.length&&/^\d+$/.test(chu(y))).pop());cong(o,g.reduce((a,r)=>a+tong(r.kho),0));
  g.forEach(r=>{const c=[...r.kho,...ngoai(r)],a=tong(c,x=>x.tt===TT[0]),b=tong(c,x=>x.tt===TT[1]);
   hang(tb,{'Mã EPC':`<span class="inline-flex items-center gap-1.5">${NHOM}<span class="font-mono tabular-nums">${r.epc}</span></span>`,'Trạng thái thẻ':ttNhom(r),'Mục đích sử dụng':nhanMuc(r),'Trạng thái sản phẩm':[a&&'Còn nguyên: '+a,b&&'Đã sử dụng: '+b].filter(Boolean).join('<br>')||GACH,'Lần quét gần nhất':`<span class="tabular-nums">${r.ls[0].t}</span>`,'Người gán':t(r.ls.at(-1).ai)},'di|/ro/'+r.id).lastElementChild.innerHTML=''});
  [...tb.tBodies[0].rows].filter(x=>x.cells.length>3).forEach((x,i)=>x.cells[0].textContent=i+1);return}
 if(/\/stock$/.test(u)){const the=x=>{const e=la(x);return e&&$('b',e.parentElement)};
  const a=the(/^Đang trong kho$/);if(!a)return;const cu=+chu(a);cong(a,k);cong(the(/^Đã xuất, chưa về$/),n);cong(the(/^Thất lạc$/),mat);cong(the(/^Tổng đang theo dõi$/),k+n+mat);
  const so2=(v,re,n)=>{const e=$$('*',v).filter(z=>re.test(chu(z))&&/\d$/.test(chu(z))).pop(),c=e&&($$('*',e).filter(z=>!z.children.length&&/^[+−-]?\d+$/.test(chu(z))).pop());if(c){const s=chu(c)[0];c.textContent=(/[+−-]/.test(s)?s:'')+(+chu(c).replace(/\D/g,'')+n)}};
  let ds=la(/^Đối soát tồn trong kỳ/);while(ds&&!/Tồn cuối kỳ/.test(chu(ds)))ds=ds.parentElement;
  if(ds)[[/^Nhập mới/,'vao'],[/^Nhập lại kho/,'ve'],[/^Xuất kho/,'ra'],[/^Tiêu hủy/,'huy']].forEach(([re,x])=>so2(ds,re,cg(x))),so2(ds,/^Tồn cuối kỳ/,k);
  let ng=la(/^Trong 30 ngày qua/);while(ng&&!/Tiêu hủy/.test(chu(ng)))ng=ng.parentElement;if(ng)[[/^Nhập mới/,'vao'],[/^Nhập lại kho/,'ve'],[/^Xuất kho/,'ra'],[/^Tiêu hủy/,'huy']].forEach(([re,x])=>so2(ng,re,cg(x)));
  const os=la(/^\d+ ở studio ·/);if(os){const d=l=>S.px.filter(p=>p.l===l).reduce((a,p)=>a+tong(p.con),0),m=[d('studio'),d('muon'),d('vc')];let i=0;os.textContent=os.textContent.replace(/\d+/g,x=>+x+m[i++])}
  const l4=a.closest('button')?.parentElement;if(l4)cho(`<div class="rfc"><section class="ro-the"><header class="ro-dau"><div><h2>Đếm theo món, không đếm theo thẻ</h2><p>${cu} món có thẻ riêng hoặc không thẻ + ${k} món trong ${S.ro.length} nhóm = <b>${cu+k} món</b></p></div></header><div class="ro-cuon"><table class="ro-t"><thead><tr><th>Nhóm thẻ chung</th><th class="n">Món con</th><th class="n">Trong kho</th><th class="n">Ở ngoài</th><th class="n">Thẻ RFID</th></tr></thead><tbody>${S.ro.map(r=>`<tr class="ro-bam" data-ro="di|/ro/${r.id}"><td data-l="Nhóm"><b>${t(r.ten)}</b><small>${r.id}</small></td><td class="n" data-l="Món con">${mon(r).length}</td><td class="n" data-l="Trong kho"><b>${tong(r.kho)}</b></td><td class="n" data-l="Ở ngoài">${tong(ngoai(r))}</td><td class="n" data-l="Thẻ RFID">1</td></tr>`).join('')}</tbody></table></div></section></div>`,l4).style.marginTop='16px';
  const tb=$$('table',V).filter(x=>!x.closest('.rfc')).pop();if(tb)nhatKy().filter(y=>y.dau).slice(0,6).forEach(({r,x,n,dau})=>hang(tb,{'Thời gian':`<b class="font-semibold">${x.t}</b><div class="text-caption text-ov-mute">Kho Lucky</div>`,'Sản phẩm':`<div class="flex items-center gap-2.5">${anhNho(r,'size-9 rounded-lg bg-ov-chip')}<div class="min-w-0"><div class="max-w-md truncate font-medium">${t(r.ten)}</div><div class="text-caption text-ov-mute"><span class="font-mono">…${r.epc.slice(-8)}</span><br>${bangCt(r,x,1)}</div></div></div>`,'Nghiệp vụ':nhanNV(x.nv),'Từ':`${t(x.tu===NGOAI&&x.nv==='Nhập mới'?'Nhận hàng':x.tu)} <span class="text-ov-mute">→</span> ${t(x.den)}`,'Thay đổi':`<span class="${dau>0?'text-ov-good':'text-ov-crit'}">${dau>0?'+':'−'}${n}</span>`,'Tồn trước':`${x.sau-dau*n} <span class="text-ov-mute">→</span> <b>${x.sau}</b>`,'Người thực hiện':t(x.ai)},'di|/ro/'+r.id));return}
 if(u===VAI[vai])tongQuan(V)
}

/* ---------- Tổng quan: đếm theo món, không đếm theo thẻ (chốt 29/12/2026) ----------
   Số chụp từ hệ thống chỉ có món thẻ riêng và không thẻ; món trong nhóm (Thẻ chung) cộng thêm ở đây. Nhóm mẫu nằm ở Kho Lucky nên MIN, MIT không cộng. */
const KHONGTHE={'Toàn kho':9,LUCKY:7,MIN:0,MIT:1};
function tongQuan(V){const g0=la(/^Thẻ RFID đã gán$/);if(!g0)return;const so=e=>+chu(e).replace(/\D/g,'');
 const nutKho=$$('button,a,span',V).filter(e=>!e.children.length&&KHONGTHE[chu(e)]!=null),kho=chu(nutKho.length===1?nutKho[0]:nutKho.find(e=>e.closest('[aria-pressed=true],[aria-selected=true],[aria-current],[data-state=on],[data-state=active]')||/bg-(ov-ink|foreground)\b/.test(e.className))||nutKho[0]);
 const ro=/^MI[NT]$/.test(kho)?[]:S.ro,d=l=>ro.length?S.px.filter(p=>p.l===l).reduce((a,p)=>a+tong(p.con),0):0,cg=x=>ro.reduce((a,r)=>a+r[x],0);
 const nh={in:ro.reduce((a,r)=>a+tong(r.kho),0),st:d('studio'),mu:d('muon'),vc:d('vc'),mat:cg('mat')},chung=nh.in+nh.st+nh.mu+nh.vc+nh.mat;
 // Hàng theo trạng thái (lấy tổng gốc trước khi cộng)
 const h3=la(/^Thẻ theo trạng thái$/),sec=h3.closest('section'),tongG=la(/^\d+ thẻ$/,h3.parentElement),goc=so(tongG),T=goc+chung,li=x=>$$('li',sec).find(e=>chu(e).startsWith(x));
 h3.textContent='Hàng theo trạng thái';tongG.textContent=T+' món';
 const tt=[['Trong kho',nh.in,'bg-ov-st-in'],['Đang ở studio',nh.st,'bg-ov-y1'],['Đang mượn',nh.mu,'bg-ov-st-out'],['Thất lạc',nh.mat,'bg-ov-st-lost'],['Đang vận chuyển / khác',nh.vc,'bg-ov-mute']].map(([n,c,m])=>{const e=li(n),v=+chu(e).match(/\d+$/)[0]+c;e.lastChild.textContent=n+' '+v;return[n,v,m]});
 const thanh=$('[role=img]',sec);thanh.setAttribute('aria-label','Hàng theo trạng thái');thanh.innerHTML=tt.filter(x=>x[1]).map(([n,v,m])=>`<i class="block h-full ${m}" title="${n}: ${v} món" style="width:${v/T*100}%"></i>`).join('');
 // 4 thẻ số
 const the=x=>{const e=la(x);return e&&{ten:e,so:$('b',e.parentElement),phu:$('small',e.closest('a,button'))}},moi=so($('em',g0.closest('a')))+cg('vao');
 const sp=the(/^Sản phẩm$/);if(sp?.phu)sp.phu.textContent=T+' món đang quản lý';
 const mu=the(/^Thẻ đang mượn$/);if(mu){mu.ten.textContent='Đang mượn';mu.so.textContent=tt[2][1]+' món';mu.phu.textContent=tt[3][1]+' món thất lạc'}
 const kt=Math.min(KHONGTHE[kho]??0,goc),rieng=goc-kt,a=g0.closest('a'),luoi=a.parentElement;luoi.classList.add('tq-luoi');
 const o=document.createElement('div');o.className='tq-hang';
 o.innerHTML=`<button type="button" class="tq-tong" data-ro="di|${dsDonVi()}"><span>Hàng đang quản lý</span><b>${T} món</b><small>+${moi} món trong 7 ngày</small></button><div class="tq-kieu"><div class="tq-thanh" aria-hidden="true">${[[rieng,'r'],[chung,'c'],[kt,'k']].filter(x=>x[0]).map(([n,c])=>`<i class="${c}" style="flex:${n}"></i>`).join('')}</div>${[['r','Có thẻ','Thẻ riêng',rieng+' thẻ',rieng],['c','chung','Thẻ chung',ro.length+' nhóm',chung],['k','Không thẻ','Không thẻ','0 thẻ',kt]].map(([c,k,n,p,v])=>`<button type="button" data-ro="locdv|${k}" aria-label="${n}: ${v} món, mở danh sách đơn vị"><i class="${c}"></i><span>${n}</span><small>${p}</small><b>${v} món</b></button>`).join('')}</div>`;
 a.replaceWith(o);
 // Tồn kho
 const e=$$('*',V).find(x=>/^thẻ ?đang có trong kho|^đang có trong kho/.test(chu(x))&&x.children.length<3)||la(/đang có trong kho/);let h=e;while(h&&!/^\d+/.test(chu(h)))h=h.parentElement;
 const c=h&&$$('*',h).find(x=>!x.children.length&&/^\d+$/.test(chu(x)));if(c){const cu=+chu(c);c.textContent=cu+nh.in;$$('*',h).forEach(x=>{if(!x.children.length&&chu(x)==='thẻ')x.textContent='món'});
  const n=chung-nh.in;if(ro.length)cho(`<div class="rfc"><button type="button" class="ro-dong" data-ro="di|/stock">${cu} món thẻ riêng, không thẻ + ${nh.in} món trong ${ro.length} nhóm${n?` · ${n} món của nhóm đang ở ngoài`:''} ›</button></div>`,h.closest('.flex')||h)}
 // Mục đích sử dụng: mỗi nhóm tính vào mục đích đầu tiên của nhóm
 const nhan=la(/^thẻ có nhãn$/),svg=nhan?.closest('svg'),ul=svg?.parentElement.querySelector('ul');
 if(ul){const D=$$('li',ul).map(x=>{const y=$$('span',x);return{x,mau:y[0],ten:y[1],so:y[2],pt:y[3],n:+chu(y[2])}});
  ro.forEach(r=>{const m=r.nh?.muc?.[0],q=tong(r.kho)+tong(ngoai(r))+r.mat;if(!m)return;let z=D.find(y=>chu(y.ten)===m);if(!z&&(z=D.filter(y=>!y.n).pop()))z.ten.textContent=m;if(z)z.n+=q});
  const tg=D.reduce((a,y)=>a+y.n,0),C=2*Math.PI*48;$$('circle',svg).slice(1).forEach(x=>x.remove());let dau=0,mi=0;nhan.textContent='món có nhãn';nhan.previousElementSibling.textContent=tg;
  D.sort((a,b)=>b.n-a.n).forEach(y=>{ul.append(y.x);y.so.textContent=y.n;y.pt.textContent=(tg?Math.round(y.n/tg*100):0)+'%';y.mau.className=y.mau.className.replace(/bg-ov-(m-\d+|track)/,y.n?'bg-ov-m-'+mi:'bg-ov-track');if(!y.n)return;
   const dai=y.n/tg*C,v=document.createElementNS('http://www.w3.org/2000/svg','circle');Object.entries({cx:65,cy:65,r:48,fill:'none','stroke-width':18,'stroke-dasharray':`${Math.max(dai-2,1)} ${C}`,'stroke-dashoffset':-dau,transform:'rotate(-90 65 65)',class:'stroke-ov-m-'+mi++}).forEach(([k,w])=>v.setAttribute(k,w));
   const ti=document.createElementNS('http://www.w3.org/2000/svg','title');ti.textContent=`${chu(y.ten)}: ${y.n} món`;v.append(ti);svg.insertBefore(v,$('text',svg));dau+=dai})}
 // khung từng kho (Quản kho, Admin)
 $$('dt',V).filter(x=>chu(x)==='Thẻ RFID').forEach(x=>{x.textContent='Số món';const s=x.closest('section'),dd=x.nextElementSibling;if(!ro.length||!/^Kho Lucky/.test(chu($('h3',s))))return;
  const cu=+chu(dd),v=$('svg',s),t0=$('text',v),trong=Math.round(cu*parseInt(chu(t0))/100)+nh.in,moiT=cu+chung,pt=Math.round(trong/moiT*100),vong=$$('circle',v)[1];dd.textContent=moiT;t0.textContent=pt+'%';vong.setAttribute('stroke-dasharray',`${trong/moiT*292.168} 292.168`);v.setAttribute('aria-label',`Kho Lucky: tỉ lệ món trong kho: ${pt}%`);
  cong($$('dt',s).find(y=>chu(y)==='Đang mượn')?.nextElementSibling,nh.mu)});
}

function trang(u,q){if(q&&q.get('canh'))canh(q.get('canh'));
 const m=u.match(/\/ro\/(phieu\/)?([\w-]+)$/);const x=m&&(m[1]?S.px.find(p=>p.id===m[2]):roi(m[2]));trave=!!(q&&q.get('trave'));quetDung=false;Q={};tab=q&&q.get('tab')||'mon';mtab=tab==='ls'?'ls':tab==='dot'?'con':'con';sauDem=()=>{};
 if(!x){vung().innerHTML=`<div class="rfc"><section class="ro-the"><h2>Không tìm thấy ${t(m?m[2]:'nhóm')}</h2><p class="ro-g">Dữ liệu mẫu có thể đã được đặt lại.</p><div class="ro-nut">${nut('di|'+dsDonVi(),'Về danh sách đơn vị','p')}</div></section></div>`;return}
 m[1]?trangPhieu(x):q&&q.get('sua')?trangSua(x):trangRo(x);sau.hien=x;if(q&&q.get('chuyen'))setTimeout(()=>A.mochuyen(x.id),0)}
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
function hopGiam(k,r,p){const ds=[];(p?p.con:r.kho).forEach(x=>{const m=x.it+'|'+x.tt,c=ds.find(y=>y.k===m);c?c.q+=x.q:ds.push({k:m,it:x.it,tt:x.tt,q:x.q})});if(!ds.length)return nhan('Nhóm đang trống');
 D.mon=ds.some(x=>x.k===D.mon)?D.mon:ds[0].k;const c=ds.find(x=>x.k===D.mon);Q.gi=Math.max(1,Math.min(Q.gi||1,c.q));
 hop(`<h2>${k==='mat'?'Báo thất lạc':'Tiêu hủy'} món trong ${t(r.ten)}</h2><p class="ro-g">${p?`Món đang ở ${t(p.noi)}. `:''}Chỉ trừ số món bạn nhập. Nhóm và thẻ RFID vẫn giữ nguyên.</p>${f1('Món',chon('D.mon',ds.map(x=>[x.k,`${tenMon(r,x.it)} · ${x.tt} (còn ${x.q})`]),D.mon))}${f1('Số lượng',dem('gi',c.q,1))}${f1('Lý do',o1('D.gc',D.gc||'',k==='mat'?'vd: kiểm kho thiếu':'vd: hết hạn'),1)}
 <div class="ro-cuoi">${nut('dong','Hủy')}${nut('okgiam|'+k+'|'+r.id+(p?'|'+p.id:''),k==='mat'?'Báo thất lạc':'Tiêu hủy','d')}</div>`)}
// nút ⋯ ở chi tiết nhóm: cùng tên việc với chi tiết đơn vị của hệ thống, chỉ hiện việc đang làm được
const VIECN={mat:['Báo thất lạc','Thất lạc'],huy:['Tiêu hủy','Đã tiêu hủy'],xuat:['Xuất kho',''],tra:['Nhận trả về kho',''],tim:['Báo đã tìm thấy',''],hoan:['Hoàn về kho','']};
const phieuNgoai=r=>phieuCua(r).filter(p=>(p.l==='studio'||p.l==='muon')&&p.con.length);
function dongViec(r,k){const o={},them1=(x,o1,tu,p)=>{const m=[x.it,kTT(x),o1,p?.id||''].join('|');(o[m]??={it:x.it,tt:x.tt,k:kTT(x),ten:tenTT(x),gc:x.gc||'',o:o1,noi:p?x.noi:'',nhan:x.nhan,tu,p,c:0}).c+=x.q};
 if(/^(mat|huy|xuat)$/.test(k))r.kho.filter(x=>x.nhan!==CHO).forEach(x=>them1(x,'Trong kho',r.kho));
 if(k==='mat')phieuNgoai(r).forEach(p=>p.con.forEach(x=>them1(x,p.l==='studio'?x.nhan||'Tại studio':'Đang cho mượn',p.con,p)));
 if(k==='tim')(r.roi||[]).filter(x=>x.nhan==='Thất lạc').forEach(x=>them1(x,x.nhan,r.roi));
 if(k==='hoan')(r.roi||[]).filter(x=>x.nhan.startsWith('Đã rời kho')).forEach(x=>them1(x,x.nhan,r.roi));
 return Object.values(o).sort((a,b)=>a.it.localeCompare(b.it)||THUNHAN.indexOf(a.o)-THUNHAN.indexOf(b.o))}
const lamDuoc=(r,k)=>k==='tra'?phieuNgoai(r).length:dongViec(r,k).length;
const menuNhom=r=>{const v=['tra','mat','tim','huy','xuat','hoan'].filter(k=>lamDuoc(r,k));return v.length?`<div class="rfc ro-mn"><button type="button" class="ro-3c" data-ro="mnhom" aria-label="Thao tác cho nhóm" aria-haspopup="menu" aria-expanded="false">⋯</button><div class="ro-mds" role="menu" hidden>${v.map(k=>`<button type="button" role="menuitem" data-ro="viec|${k}|${r.id}">${VIECN[k][0]}</button>`).join('')}</div></div>`:''};
const dongMn=()=>{const m=$('.ro-mds');if(m&&!m.hidden){m.hidden=true;$('.ro-3c').setAttribute('aria-expanded','false')}};
document.addEventListener('click',e=>{if(!e.target.closest('[data-ro=mnhom]'))dongMn()},true);
function hopViec(k,r){const ten=VIECN[k][0];
 if(k==='tra'){const ds=phieuNgoai(r);if(ds.length===1)return di2(`/ro/phieu/${ds[0].id}?trave=1`);
  return hop(`<h2>${ten}</h2><p class="ro-g">Chọn phiếu có hàng vừa về:</p><div class="ro-cp">${ds.map(p=>`<button type="button" class="ro-b" data-ro="chonphieu|${p.id}"><span>${p.id} · ${t(gomNoi(p.con))}</span><small>${LOAI[p.l][0]}</small></button>`).join('')}</div><div class="ro-cuoi">${nut('dong','Hủy')}</div>`)}
 const ds=hopViec.ds=dongViec(r,k),ld=k==='mat'||k==='huy';D={};Q={};
 hop(`<h2>${ten}</h2><p class="ro-g">Nhập số lượng ở dòng cần làm. Các món khác giữ nguyên.</p><div class="ro-cuon"><table class="ro-t"><thead><tr><th>Món con</th><th>Đang ở</th><th class="n">Có</th><th>Số lượng</th></tr></thead><tbody>${ds.map((x,i)=>`<tr><td data-l="Món con"><span><b>${t(tenMon(r,x.it))}</b><small>${t(x.k)}</small></span></td><td data-l="Đang ở"><span>${t(x.o)}${x.noi?`<small>${t(x.noi)}</small>`:''}</span></td><td class="n" data-l="Có">${x.c}</td><td data-l="Số lượng">${dem('v'+i,x.c)}</td></tr>`).join('')}</tbody></table></div>
 ${k==='xuat'?f1('Lý do',chon('D.ld',['Trả brand','Tặng / tiêu hao','Thanh lý','Xuất kho (lý do khác)'],'Trả brand')):ld?f1('Lý do',o1('D.gc','',k==='mat'?'vd: kiểm kho thiếu':'vd: hết hạn'),1):''}
 <div class="ro-cuoi"><span class="ro-g" id="roTom"></span>${nut('dong','Hủy')}${nut(`okviec|${k}|${r.id}`,ten,ld?'d':'p','id="roOk"')}</div>`);
 $('.ro-hop').classList.add('rong');D.ld='Trả brand';
 sauDem=()=>{const b=$('#roOk');if(!b)return;const n=ds.reduce((a,x,i)=>a+(Q['v'+i]||0),0);b.textContent=n?`${ten} ${n} món`:ten;b.disabled=!n};sauDem()}
function lamViec(k,r){const ld=k==='mat'||k==='huy';if(ld&&!(D.gc||'').trim())return nhan('Còn thiếu: lý do');
 const chonDs=hopViec.ds.map((x,i)=>({...x,q:Q['v'+i]||0})).filter(x=>x.q);if(!chonDs.length)return;
 const theoNoi={};let n=0;chonDs.forEach(y=>{const l=lay(y.tu,x=>khop(y)(x)&&(y.p?x.noi===y.noi:!y.nhan||x.nhan===y.nhan),y.q),sach=l.map(({noi:_,nhan:_n,...x})=>x);n+=y.q;
  if(k==='tim'||k==='hoan')sach.forEach(x=>them(r.kho,x));else roiKho(r,sach,k==='xuat'?nhanRoi(D.ld):VIECN[k][1]);
  if(y.p){(y.p.mat??={})[y.it]=(y.p.mat[y.it]||0)+y.q;ghiP(y.p,'Báo thất lạc',`${y.q} ${tenMon(r,y.it)} ${chuTT(y)} · ${D.gc}`)}
  const tu=k==='tim'||k==='hoan'?NGOAI:y.noi||KHO;(theoNoi[tu]??=[]).push(y)});
 if(ld)r[k]+=n;else if(k==='xuat')r.ra+=n;else if(k==='tim')r.mat-=n;else r.ve+=n;
 const ve=k==='tim'||k==='hoan';Object.entries(theoNoi).forEach(([tu,l])=>ghi(r,`${k==='xuat'?`Xuất hẳn (${D.ld})`:VIECN[k][0]}: ${l.map(y=>`${y.q} ${tenMon(r,y.it)} ${chuTT(y)}`).join(', ')}${ld?' · '+D.gc:''}`,{nv:k==='mat'?'Thất lạc':VIECN[k][0],tu,den:ve?KHO:NGOAI,ct:l.map(y=>({it:y.it,tt:y.tt,q:y.q,tc:y.ten,gc:y.gc}))}));
 luu();dongHop();trangRo(r);nhan(`${VIECN[k][0]} ${n} món. Trong kho còn ${tong(r.kho)} món`)}

/* ---------- xuất Excel ---------- */
const dongO=e=>(e?.innerText||'').split('\n').map(x=>x.trim()).filter(Boolean);
// Tồn kho: nhật ký ra / vào. Nhóm tách mỗi phân loại một dòng; thẻ riêng lấy từ bảng đang hiện trên màn
function excelTon(){const rows=nhatKy().flatMap(({r,x,dau})=>x.ct.map(c=>[x.t,x.nv,'Theo nhóm',`${r.ten} · ${r.id}`,r.epc,tenSP(r.ten2[c.it].sp),c.it,tenMon(r,c.it),hienTT(c),c.gc||'',c.q,dau*c.q,x.tu,x.den,x.ai]));
 const tb=$$('table',vung()).filter(x=>!x.closest('.rfc')).pop(),ten=tb?$$('thead th',tb).map(chu):[],o=(tr,k)=>tr.cells[ten.findIndex(x=>x.startsWith(k))];
 if(tb)$$('tbody tr:not(.ro-hang):not(.ro-mo)',tb).filter(x=>x.cells.length===ten.length).forEach(tr=>{const sp=dongO(o(tr,'Sản phẩm')),ma=sp.find(x=>/^…?[0-9A-F]{6,}$/i.test(x))||'',[tu,den]=dongO(o(tr,'Từ')).join(' ').split(/\s*→\s*/),d=+(chu(o(tr,'Thay đổi')).replace(/[−–]/,'-').match(/-?\d+/)||[0])[0];
  rows.push([dongO(o(tr,'Thời gian'))[0]||'',chu(o(tr,'Nghiệp vụ')),'Từng món','',ma,sp[0]||'','','','','',Math.abs(d),d,tu||'',den||'',chu(o(tr,'Người thực hiện'))])});
 xlsxDownload('ton-kho-nhat-ky.xlsx',{sheet:'Nhật ký ra vào kho',title:'Nhật ký ra / vào kho',head:['Thời gian','Nghiệp vụ','Quản lý','Nhóm','Mã thẻ','Sản phẩm','Mã món con','Phân loại','Tình trạng','Ghi chú tình trạng','Số lượng','Thay đổi tồn','Từ','Đến','Người thực hiện'],rows,widths:[17,16,13,20,28,28,15,14,14,24,10,14,18,18,16]});nhan(`Đã tải file Excel, ${rows.length} dòng`)}
// Chi tiết nhóm: tồn từng phân loại theo tình trạng, đợt nhập và nơi đang giữ
function excelRo(r){const rows=[...r.kho.map(x=>({...x,noi:KHO})),...ngoai(r)].sort((a,b)=>a.it.localeCompare(b.it)).map(x=>[r.id,r.ten,r.epc,tenSP(r.ten2[x.it].sp),x.it,tenMon(r,x.it),hienTT(x),x.gc||'',x.q,x.noi,x.d,x.hsd||'',x.mo||'',x.pao?`${x.pao} ${x.dv}`:'',hanMo(x)?hanChu(x):'']);
 if(!rows.length)return nhan('Nhóm đang trống');xlsxDownload(`nhom-${r.id}.xlsx`,{sheet:r.id,title:`Món con trong ${r.ten} · ${r.id}`,head:['Mã nhóm','Tên nhóm','Mã thẻ','Sản phẩm','Mã món con','Phân loại','Tình trạng','Ghi chú tình trạng','Số lượng','Đang ở','Ngày nhập','Hạn sử dụng',MO,'PAO','Hạn sau mở'],rows,widths:[12,16,28,28,15,14,14,24,10,16,13,13,24,12,15]});nhan(`Đã tải file Excel, ${rows.length} dòng`)}

/* ---------- thao tác ---------- */
const xong=(u,m)=>{luu();di2(u);setTimeout(()=>nhan(m),250)};
const A={
 locdv:k=>{tabLoc.chung=false;tabLoc.muon=k;di2(dsDonVi())},
 locchung:()=>{tabLoc.chung=true;tabLoc.ve()},excel:id=>excelRo(roi(id)),di:u=>di2(u),dong:()=>{trave=false;dongHop()},tab:k=>{tab=k;trangRo(sau.hien)},mtab:k=>{mtab=k;trangRo(sau.hien)},
 buoc:(...a)=>{const d=+a.pop(),k=a.join('|');datSo(k,(Q[k]||0)+d)},
 kieu:c=>{const k=c==='khong',dang=/untagged$/.test(trU);if(k&&dang)return;if(k!==dang){GIU=chup();return di(trU.replace(/(new|untagged)$/,k?'untagged':'new')+(c==='1'?'?kieu=chung':''))}sau.chung=!!c;THE=[];cu='';$$('.ro-chen',vung()).forEach(e=>e.remove());PL=PL.map(x=>({...x}));khungPL();sau(trU,null);veThe();kiemThe()},
 nhapthem:id=>di2((WEB&&vai==='admin'?'/tags':'/waiting')+'/new?kieu=chung&ro='+id),
 moxuat:(l,id)=>di2(tao(l)+'?ro='+id),
 tra:id=>{sau.tra=id;$$('.ro-chen',vung()).forEach(e=>e.remove());sau(trU,null)},
 quetchon:id=>{P.ro=id;Q={};chonMon()},bochon:()=>{P.ro='';Q={};chonMon();tomXuat()},
 gui:()=>{const r=roi(P.ro),d=dongChon();if(!d.length)return;const noi=noiNhan(),V=vung(),i=$$('input',V).filter(x=>!x.closest('.rfc'));
  if(P.l==='xk'){let n=0;const ten=d.map(y=>{n+=y.q;roiKho(r,lay(r.kho,khop(y),y.q),nhanRoi(noi));return`${y.q} ${tenMon(r,y.it)} ${chuTT(y)}`});r.ra+=n;ghi(r,`Xuất hẳn (${noi}): ${ten.join(', ')} → Ngoài kho`,{nv:'Xuất kho',tu:KHO,den:NGOAI,ct:d});return xong('/ro/'+r.id,`Đã xuất ${n} món, nhóm còn ${tong(r.kho)} món`)}
  const h=i.find(x=>x.placeholder==='dd/mm/yyyy'),p=taoPhieu(P.l,r,d,{noi,...(P.l==='muon'?tenNguoi():{}),han:h?h.value:'',gc:(i.at(-1)&&i.at(-1)!==h?i.at(-1).value:'')});xong('/ro/phieu/'+p.id,P.l==='muon'?`Đã gửi yêu cầu mượn ${tong(d)} món`:`Đã mang ra ${tong(d)} món, nhóm còn ${tong(r.kho)} món`)},
 guile:()=>guiLe(),gialeq:()=>{const e=leKe();e?themLe(e):nhan('Hết thẻ riêng đang trong kho')},bole:i=>{P.le.splice(+i,1);chonMon();tomXuat()},
 giahoi:()=>{const v=hoi.gia(),e=$('[data-ri="D.hoi"]');if(!v)return nhan('Không còn đơn vị nào của sản phẩm này trong kho');D.hoi=e.value=v},okhoi:()=>{const v=(D.hoi||'').trim();if(!v)return nhan('Còn thiếu: '+hoi.ten.toLowerCase());if(hoi.gia){const x=traLe(v);if(x.loi)return nhan(x.loi)}dongHop();hoi.cb(v)},
 duyet:id=>{const p=S.px.find(x=>x.id===id),r=roi(p.ro),th=p.yc.find(y=>tong(r.kho,khop(y))<y.q);if(th)return nhan(`Không đủ ${tenMon(r,th.it)} trong nhóm`);giao(p);luu();trangPhieu(p);nhan(`Đã bàn giao, nhóm còn ${tong(r.kho)} món`)},
 mochuyen:id=>{D={};Q={};hopChuyen(S.px.find(x=>x.id===id))},
 okchuyen:id=>{const p=S.px.find(x=>x.id===id),[it,noi,tt]=D.mon.split('|'),q=Q.ch;chuyen(p,it,noi,tt,q,D.den,D.tt2,D.gc||'');luu();dongHop();trangPhieu(p);nhan(`Đã chuyển ${q} món sang ${D.den}. Tồn kho không đổi.`)},
 trave:v=>{trave=!!v;quetDung=false;Q={};trangPhieu(sau.hien)},quettra:()=>{quetDung=true;trangPhieu(sau.hien)},
 nhanve:id=>{const p=S.px.find(x=>x.id===id),ds=trangPhieu.H.map((h,i)=>({it:h.it,noi:h.noi,a:Q['a'+i]||0,b:Q['b'+i]||0})).filter(x=>x.a+x.b),n=nhanVe(p,ds,Q.gc||'',dmy(Q.mo)?Q.mo:'',Q.pao||'',Q.dv||'tháng');trave=false;Q={};luu();dongHop();trangPhieu(p);const r=roi(p.ro);nhan(`Đã nhập lại ${n} món, nhóm còn ${tong(r.kho)} món`)},
 mnhom:()=>{const m=$('.ro-mds'),h=!m.hidden;m.hidden=h;$('.ro-3c').setAttribute('aria-expanded',String(!h))},viec:(k,id)=>{dongMn();hopViec(k,roi(id))},okviec:(k,id)=>lamViec(k,roi(id)),chonphieu:id=>{dongHop();di2(`/ro/phieu/${id}?trave=1`)},
 matp:id=>{D={};Q={};const p=S.px.find(x=>x.id===id);hopGiam('mat',roi(p.ro),p);D.k='mat';D.r=p.ro;D.p=id},
 giam:(k,id)=>{D={};Q={};hopGiam(k,roi(id));D.k=k;D.r=id},
 okgiam:(k,id,px)=>{const r=roi(id),p=px&&S.px.find(x=>x.id===px),[it,tt]=D.mon.split('|'),q=Q.gi;if(!(D.gc||'').trim())return nhan('Còn thiếu: lý do');roiKho(r,lay(p?p.con:r.kho,x=>x.it===it&&x.tt===tt,q).map(({noi:_,...x})=>x),k==='mat'?'Thất lạc':'Đã tiêu hủy');r[k]+=q;if(p){(p.mat??={})[it]=(p.mat[it]||0)+q;ghiP(p,'Báo thất lạc',`${q} ${tenMon(r,it)} ${tt.toLowerCase()} · ${D.gc}`)}ghi(r,`${k==='mat'?'Báo thất lạc':'Tiêu hủy'} ${q} món: ${tenMon(r,it)} ${tt.toLowerCase()} · ${D.gc}`,{nv:k==='mat'?'Thất lạc':'Tiêu hủy',tu:p?p.noi:KHO,den:NGOAI,ct:[{it,tt,q}]});luu();dongHop();p?trangPhieu(p):trangRo(r);nhan(`Đã ghi nhận, nhóm còn ${tong(r.kho)} món`)}
};
function datSo(k,v){const e=$(`[data-rq="${CSS.escape(k)}"]`);if(!e)return;const m=+e.max,i=k==='ch'||k==='gi'?1:0;Q[k]=Math.max(i,Math.min(m,Math.floor(v)||0));e.value=Q[k];sauDem(k)}
function gan(k,v){if(/^(gc|mo|pao|dv)$/.test(k)&&trave){Q[k]=v;return}
 if(k.startsWith('D.')){D[k.slice(2)]=v;if(k==='D.mon'){delete D.tt2;const p=$('[data-ro^="okchuyen"]');p?hopChuyen(S.px.find(x=>x.id===p.dataset.ro.split('|')[1])):hopGiam(D.k,roi(D.r),S.px.find(x=>x.id===D.p))}return}
 if(k==='timmon'){const q=bo(v.trim()),e=$('#roTim');e.innerHTML=q?S.ro.flatMap(r=>mon(r).filter(i=>bo(tenMon(r,i)+' '+i+' '+tenSP(r.ten2[i].sp)).includes(q)).map(i=>`<button type="button" data-ro="quetchon|${r.id}"><b>${t(tenMon(r,i))}</b> · ở ${t(r.ten)} ${r.id} · còn ${tong(r.kho,x=>x.it===i)}</button>`)).join('')||'<p class="ro-g">Không có nhóm nào chứa món này</p>':'';return}
}

/* chặn ở pha đầu để phần bấm, gõ chung của prototype không xử lý trùng */
const nutExcel=e=>{const b=WEB&&/\/stock$/.test(trU)&&e.target.closest('button');return b&&!b.closest('.rfc')&&/^Xuất Excel$/.test(chu(b))};
// nhóm còn món (trong kho hoặc đang ở ngoài) thì không cho gỡ thẻ
const nhomConMon=()=>$$('tr.ro-hang:has([data-slot=checkbox][aria-checked=true])',vung()).map(x=>roi((x.dataset.ro||'').split('/ro/')[1])).filter(r=>r&&tong(r.kho)+tong(ngoai(r)));
document.addEventListener('click',e=>{if(e.target.closest('.ro-hang [data-slot=checkbox]'))return;
 const bg=WEB&&e.target.closest('button');if(bg&&!bg.closest('.rfc')&&chu(bg)==='Gỡ'){const r=nhomConMon()[0];if(r){e.preventDefault();e.stopPropagation();return nhan(`Chưa gỡ được: nhóm ${r.ten} còn ${tong(r.kho)+tong(ngoai(r))} món. Xử lý hết món rồi mới gỡ thẻ`)}}
 if(bg&&coLe()&&$('#roChon')&&vung().contains(bg)&&!bg.closest('.rfc')){if(chu(bg)==='Thêm'){e.preventDefault();e.stopPropagation();const i=$('input',bg.closest('form'));i.value.trim()&&nhapLe(i);return}
  if(/^Tạo phiếu/.test(chu(bg))&&!P.le.length&&!dongChon().length){e.preventDefault();e.stopPropagation();return nhan(P.ro?'Chọn số lượng món trong nhóm trước':'Quét ít nhất một món trước khi tạo phiếu')}}
 const c=e.target.closest('[data-ro]');if(nutExcel(e)){e.preventDefault();e.stopPropagation();return excelTon()}
 if(c){if(c.tagName==='TR'&&e.target.closest('button,a,[data-slot=checkbox]')&&e.target.closest('button,a,[data-slot=checkbox]')!==c&&!e.target.closest('.ro-mui'))return;
  e.preventDefault();e.stopPropagation();if(c.disabled)return;if(WEB&&lop.innerHTML)dong();const[k,...a]=c.dataset.ro.split('|');A[k]?.(...a);return}
 if(!WEB)return;if(e.target.closest('.rfc'))e.stopPropagation();else if(P)setTimeout(tomXuat,60)},true);
document.addEventListener('input',e=>{const i=e.target;if(!i.closest('.rfc'))return;e.stopPropagation();if(i.dataset.ri&&i.tagName!=='SELECT')gan(i.dataset.ri,i.value)},true);
document.addEventListener('change',e=>{const i=e.target;if(!i.closest('.rfc')){if(P)setTimeout(tomXuat,0);return}e.stopPropagation();if(i.dataset.rq)datSo(i.dataset.rq,+i.value);else if(i.dataset.ri)gan(i.dataset.ri,i.value)},true);
const nhapLe=i=>{const v=i.value.split(/[\s,;]+/).filter(Boolean);i.value='';v.forEach(x=>{const r=roi(x.toUpperCase());r?(P.le.length?nhan('Phiếu đang có thẻ riêng. Bỏ ra rồi mới quét thẻ nhóm'):A.quetchon(r.id)):themLe(x)})};
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&WEB&&coLe()&&$('#roChon')&&e.target.matches('input')&&vung().contains(e.target)&&/EPC/.test(e.target.placeholder)){e.preventDefault();e.stopPropagation();nhapLe(e.target);return}if(e.key==='Escape')dongHop();if(e.key==='Enter'){const i=e.target;if(WEB&&i.tagName==='INPUT'&&!i.closest('.rfc')){const r=roi(i.value.trim().toUpperCase());if(r&&P&&$('#roChon')){e.preventDefault();e.stopPropagation();i.value='';A.quetchon(r.id)}else if(r&&/\/search$/.test(trU)){e.preventDefault();e.stopPropagation();A.tra(r.id)}}}},true);

const st=document.createElement('style');st.textContent=`
.rfc{--p:#f2c200;--ink:#15181b;--mu:#59616a;--li:#e1dfd9;--ne:#f5f4f0;font-family:Roboto,sans-serif;color:var(--ink);font-size:14px;line-height:1.45;letter-spacing:normal}
.tq-hang{--p:#f2c200;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.7fr);gap:18px;align-items:center;background:#fff;border-radius:18px;padding:14px 18px;color:#15181b;font-family:inherit;box-shadow:0 6px 20px rgba(30,28,22,.05)}
.tq-hang button{border:0;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer;border-radius:8px}.tq-hang small{color:#59616a;font-size:13px}
.tq-tong{display:grid;gap:4px;padding:0}.tq-tong span{font-size:13px;color:#59616a}.tq-tong b{font-size:22px;line-height:1.25;font-weight:700;white-space:nowrap}
.tq-thanh{display:flex;gap:2px;height:8px;border-radius:4px;overflow:hidden;margin-bottom:6px}.tq-hang i.r{background:#232325}.tq-hang i.c{background:#f2c200}.tq-hang i.k{background:#b9b3a6}
.tq-kieu button{display:grid;grid-template-columns:10px minmax(0,1fr) auto 58px;gap:8px;align-items:center;width:100%;padding:4px 6px;margin:0;font-size:14px}.tq-kieu button:hover{background:#f5f4f0}.tq-kieu button i{width:10px;height:10px;border-radius:3px}.tq-kieu button span{white-space:nowrap}.tq-kieu button b{font-weight:600;text-align:right;white-space:nowrap}
@media(min-width:1024px){.tq-luoi{grid-template-columns:minmax(0,2fr) repeat(3,minmax(0,1fr))!important}}@media(min-width:640px) and (max-width:1023px){.tq-luoi{grid-template-columns:repeat(3,minmax(0,1fr))!important}.tq-hang{grid-column:1/-1}}
@media(max-width:639px){.tq-luoi>.tq-hang,.tq-luoi>:last-child{grid-column:1/-1}.tq-hang{grid-template-columns:minmax(0,1fr);gap:12px}.tq-kieu button{min-height:44px;padding:4px 0}}
main>.rfc{display:grid;gap:16px}.rfc *{box-sizing:border-box}.rfc svg{display:block}
.rfc h1,.rfc h2,.rfc p{margin:0}.rfc h1{font-size:18px;font-weight:600}.rfc h2{font-size:15px;font-weight:600}.rfc small{display:block;color:var(--mu);font-size:12px;font-weight:400}.rfc a{text-decoration:underline;cursor:pointer}
.ro-tra1{display:grid;gap:8px;border:1px solid var(--bd,#e5e7ea);border-radius:10px;padding:10px 12px}.ro-tra1 small{display:block;color:var(--mu)}
.ro-g{color:var(--mu);font-size:13px}
.ro-the{background:#fff;border-radius:12px;padding:18px;box-shadow:0 1px 3px rgba(0,0,0,.08);display:grid;gap:14px;min-width:0;align-content:start}
.ro-dau{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}.ro-dau p{color:var(--mu);font-size:13px;margin-top:2px}.ro-dau>div{min-width:0}
.ro-vun{display:flex;align-items:center;gap:8px;min-width:0}.ro-vun button{width:24px;height:24px;border:1px solid var(--li);border-radius:8px;background:#fff;line-height:1;flex:none}.ro-vun a{color:var(--mu);text-decoration:none;white-space:nowrap}.ro-vun em{color:var(--mu);font-style:normal}.ro-vun b{font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ro-toi{display:flex;align-items:center;gap:16px;background:#222326;color:#fff;border-radius:12px;padding:16px 18px;flex-wrap:wrap}.ro-toi .ro-dan{flex:1;min-width:200px}.ro-toi p,.ro-toi small{color:#c9cdd2;font-size:13px;overflow-wrap:anywhere}
.ro-ic{width:44px;height:44px;flex:none;border-radius:12px;background:var(--p);color:#15181b;display:grid;place-items:center}.ro-ic svg{width:24px;height:24px}
.ro-gl{display:flex;gap:8px;flex-wrap:wrap}
.ro-so{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.ro-so>div{background:#fff;border-radius:12px;padding:14px 18px;box-shadow:0 1px 3px rgba(0,0,0,.08);min-width:0}.ro-so span{color:var(--mu);font-size:13px}.ro-so b{display:block;font-size:24px;font-weight:700;line-height:1.3;font-variant-numeric:tabular-nums}
.ro-nut{display:flex;gap:8px;flex-wrap:wrap}.ro-nut>i{flex:1}.ro-nut.g{justify-content:center}
.ro-b{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:36px;padding:6px 14px;border:1px solid #cdd2d7;border-radius:10px;background:#fff;color:#15181b;font:500 14px Roboto,sans-serif;cursor:pointer;white-space:nowrap}.ro-b:hover{background:#f1eee9}.ro-b.p{background:var(--p);border-color:var(--p)}.ro-b.p:hover{background:#e0b400}.ro-b.d{background:#c4291c;border-color:#c4291c;color:#fff}.ro-b:disabled{opacity:.5;cursor:not-allowed}.ro-b.toi{background:#2b3137;border-color:#454c54;color:#fff}.ro-b.toi:hover{background:#39414a}.ro-b.r{border-style:solid;width:100%}
.rfc button:focus-visible,.rfc input:focus-visible,.rfc select:focus-visible{outline:2px solid #f5c400;outline-offset:1px}
.ro-h{display:inline-block;flex:none;padding:3px 10px;border-radius:99px;background:#eceff2;color:#3c444c;font-size:12.5px;font-weight:500}.ro-h.x{background:#e3f4e8;color:#14532d}.ro-h.v{background:#fdf0cf;color:#6b4a00}.ro-h.c{background:#e4ecfb;color:#1e3a8a}
.ro-tab{display:flex;gap:4px;border-bottom:1px solid var(--li);overflow-x:auto;overflow-y:hidden;scrollbar-width:none}.ro-tab button{padding:8px 12px;border:0;background:none;color:var(--mu);font:500 14px Roboto,sans-serif;border-bottom:2px solid transparent;margin-bottom:-1px;white-space:nowrap;cursor:pointer}.ro-tab button.on{color:#15181b;border-color:#15181b}
@media(min-width:768px){.ro-deu .ro-t{table-layout:fixed;min-width:760px}.ro-deu .ro-t .n{text-align:left}}.ro-cuon{overflow-x:auto}.ro-t{width:100%;border-collapse:collapse;font-size:14px}.ro-t th{text-align:left;font-weight:500;color:var(--mu);font-size:13px;padding:8px 10px;border-bottom:1px solid var(--li);white-space:nowrap}.ro-t td{padding:10px;border-bottom:1px solid #efece6;vertical-align:middle}.ro-t .n{text-align:right;font-variant-numeric:tabular-nums}.ro-t b{font-weight:600}.ro-t tfoot td{border-bottom:0;color:var(--mu);background:#faf9f6}.ro-t tfoot b{color:#15181b}.ro-bam{cursor:pointer}.ro-bam:hover{background:#faf9f6}
.ro-ls{list-style:none;margin:0;padding:0;display:grid;gap:12px}.ro-ls li{position:relative;padding-left:20px}.ro-ls li:before{content:"";position:absolute;left:3px;top:7px;width:8px;height:8px;border-radius:50%;background:#cdd2d7}.ro-ls li:first-child:before{background:var(--p)}
.ro-tien{height:8px;border-radius:9px;background:#eceff2;overflow:hidden}.ro-tien i{display:block;height:100%;background:#2e7d4f}
.ro-i{width:100%;min-width:0;height:36px;border:1px solid var(--li);border-radius:10px;background:#fff;padding:4px 12px;font:400 14px Roboto,sans-serif;color:#15181b}select.ro-i{appearance:none;padding-right:28px;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2359616a' stroke-width='2'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E") no-repeat right 8px center/16px;text-overflow:ellipsis}.ro-i:disabled{background:#f1eee9;color:var(--mu)}.ro-i.n{text-align:center;padding:4px 6px}
.ro-f{display:grid;gap:6px;font-size:14px}.ro-f>span:first-child{font-weight:500}.ro-f i{color:#c4291c;font-style:normal}
.ro-st{display:inline-flex;justify-self:start;border:1px solid #cdd2d7;border-radius:10px;overflow:hidden;background:#fff}.ro-st button{width:34px;height:34px;border:0;background:#f5f4f0;font-size:18px;line-height:1;cursor:pointer}.ro-st input{width:48px;border:0;text-align:center;font:500 14px Roboto,sans-serif;appearance:textfield;-moz-appearance:textfield;background:#fff}.ro-st input::-webkit-inner-spin-button{display:none}
.ro-x{width:34px;height:34px;border:0;background:none;color:var(--mu);font-size:20px;line-height:1;cursor:pointer;flex:none}.ro-x:hover{color:#15181b}
.ro-kieu{display:grid;max-width:72rem;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-bottom:14px}.ro-kieu button{display:flex;align-items:center;gap:13px;min-width:0;text-align:left;padding:14px 16px;border:1px solid var(--li);border-radius:16px;background:#fff;color:#15181b;cursor:pointer;font:400 14px Roboto,sans-serif}.ro-kieu button:hover{border-color:#cdd2d7}.ro-kieu b{display:block;font-size:15px;font-weight:600}.ro-kieu small{margin-top:2px;font-size:13px}
.ro-kieu .ki{width:42px;height:42px;flex:none;display:grid;place-items:center;border-radius:11px;background:#f1efe9}.ro-kieu .ki svg{width:22px;height:22px}.ro-kieu .kt{flex:1;min-width:0}.ro-kieu .kr{width:18px;height:18px;flex:none;border:1px solid #b9bec4;border-radius:50%;background:#fff}
.ro-kieu button.on{border-color:#d9a900;background:#fff8de}.ro-kieu .on .ki{background:var(--p)}.ro-kieu .on .kr{border:5px solid #15181b;background:var(--p)}
.ro-bao{background:#fdf6e0;border-radius:12px;padding:14px 18px;display:grid;gap:10px}.ro-bao .ro-cuon{background:#fff;border-radius:10px;padding:0 12px}.ro-bao .ro-t td *{font-size:13px!important;line-height:1.35}
.ro-gop td{padding:6px 10px;border-bottom:0}.ro-gop tr.dau td{border-top:1px solid #dcd8d0}.ro-gop tr.dau:first-child td{border-top:0}.ro-gop tr:not(.dau) td{border-top:1px solid #f3f0ea}.ro-gop td.ten{vertical-align:top;padding-top:12px}.ro-gop .ro-st{vertical-align:middle}
@media(max-width:767px){.rfc .ro-gop tr{grid-template-columns:minmax(0,1fr) auto auto;gap:4px 12px;padding:6px 0;border-bottom:0}.rfc .ro-gop tr td,.rfc .ro-gop tr.dau td{display:block;grid-column:auto!important;padding:0;border:0;text-align:left;align-self:center}.rfc .ro-gop tr.dau td.ten{grid-column:1/-1!important;padding-top:4px}.rfc .ro-gop tr.dau:not(:first-child){border-top:1px solid #dcd8d0;margin-top:4px;padding-top:8px}.rfc .ro-gop td[data-l="Còn"]:not(:first-child):before{content:'còn';margin-right:5px;color:var(--mu);font-size:12.5px}.rfc .ro-gop td[data-l="Lấy ra"]:before{content:none!important}}
.ro-sua #plThem,.ro-sua .ro-x{display:none}.ro-sua [data-f=q]:disabled{background:#f5f4f0;color:#59616a;cursor:not-allowed}
.ro-mn{position:relative}.ro-3c{width:36px;height:36px;border:0;border-radius:8px;background:none;font-size:18px;line-height:1;cursor:pointer}.ro-3c:hover{background:#ebe8e2}.ro-mds{position:absolute;right:0;top:40px;z-index:60;min-width:170px;padding:4px;background:#fff;border:1px solid var(--li);border-radius:8px;box-shadow:0 8px 24px rgba(0,0,0,.14)}.ro-mds button{display:block;width:100%;padding:8px 10px;border:0;border-radius:5px;background:none;text-align:left;font:400 14px Roboto,sans-serif;color:inherit;cursor:pointer}.ro-mds button:hover{background:#f1eee9}
.ro-hop.rong{width:min(640px,calc(100vw - 24px))}.ro-cp{display:grid;gap:8px}.ro-cp .ro-b{justify-content:space-between;white-space:normal;text-align:left}
.ro-cuoi{display:flex;justify-content:flex-end;align-items:center;gap:8px;flex-wrap:wrap}.ro-cuoi>span{color:var(--mu);font-size:13px}
.ro-quet{display:flex;align-items:center;gap:12px;border:1px dashed #b9bec4;border-radius:12px;padding:10px 14px;flex-wrap:wrap}.ro-quet span{flex:1;min-width:160px}.ro-quet svg{width:22px;height:22px}.ro-quet.ok{border:1px solid #a7d7b6;background:#f0faf3;color:#14532d}
.ro-trong{display:grid;justify-items:center;gap:8px;border:1px dashed #cdd2d7;border-radius:12px;padding:20px 16px;text-align:center}.ro-trong>svg{width:26px;height:26px}.ro-tim{width:100%;max-width:420px}.ro-tim button{display:block;width:100%;text-align:left;padding:9px 12px;border:0;border-bottom:1px solid #efece6;background:#faf9f6;font:400 13px Roboto,sans-serif;cursor:pointer}
.ro-kh{border:1px solid var(--li);border-radius:12px;padding:14px;display:grid;gap:10px;background:#fff}
.ro-le{display:flex;align-items:center;gap:12px;min-width:0}.ro-le+.ro-le{border-top:1px solid #efece6;padding-top:10px}.ro-le>span{flex:1;min-width:0;overflow-wrap:anywhere}.ro-le b{font-weight:500}
.ro-ot{display:flex;align-items:center;gap:10px;min-width:0;white-space:normal}.ro-ot .ro-ic{width:40px;height:40px}.ro-ot b{font-weight:600;font-size:14px}
.ro-hang{cursor:pointer}@media(max-width:767px){.ro-loc>button{flex:1 1 auto;padding-inline:6px;gap:4px;font-size:12px}}.ro-nhan{display:inline-grid;grid-template-columns:max-content max-content;gap:6px 10px;align-items:center;justify-items:start;white-space:nowrap}.ro-nhan>b{font-size:13px;font-weight:600;font-variant-numeric:tabular-nums;justify-self:end}.ro-nhan>small{grid-column:1/-1;margin:-4px 0 2px 10px;color:var(--mu);font-size:12px;white-space:normal;text-align:left}.ro-nhan.ro-cx{display:grid;margin-top:4px}.ro-so5 .ro-nhan{grid-template-columns:repeat(3,max-content)}.ro-so5 .ro-nhan>span{grid-column:1}.ro-so5 .ro-nhan>b{grid-column:2}.ro-so5 .ro-nhan>small{grid-column:3;margin:0}.bg-sidebar .ro-doi{grid-template-columns:max-content max-content max-content max-content}.bg-sidebar .ro-doi>b:nth-of-type(odd){margin-right:14px}.bg-sidebar .ro-nhan>b{color:#fff}@media(max-width:767px){.bg-sidebar>div:has(>.ro-nhan){width:100%;align-items:flex-start}.bg-sidebar .ro-doi{grid-template-columns:max-content max-content}.ro-cung button:has(.ro-nhan){flex-wrap:wrap}.ro-cung .ro-nhan{width:100%}.ro-t td[data-l="Ngoài kho"]:has(.ro-nhan){grid-column:1/-1}}.ro-mui{font-size:20px;color:var(--mu)}.ro-so5{gap:12px 32px}.ro-cot{grid-template-columns:minmax(0,1fr)}.ro-cot>*{min-width:0}.ro-cot section,.ro-cung li{min-width:0}.ro-cung{grid-template-columns:minmax(0,1fr)}@media(max-width:767px){.ro-bia{max-width:160px}}
.ro-dt summary{cursor:pointer;white-space:normal}.ro-dt .ro-ct{margin-top:8px;max-width:560px;background:#fff;border-radius:10px}.ro-dt .ro-ct td,.ro-dt .ro-ct th{padding:6px 10px}
.ro-dong{border:0;background:none;padding:4px 0;color:var(--mu);font:400 13px Roboto,sans-serif;cursor:pointer;text-align:left}.ro-dong:hover{color:#15181b}
.ro-nen{position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:150}.ro-hop{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:151;width:min(460px,calc(100vw - 24px));max-height:calc(100vh - 24px);overflow:auto;background:#fff;border-radius:14px;padding:20px;display:grid;gap:14px;box-shadow:0 20px 50px rgba(0,0,0,.25)}.ro-hai{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ro-ng{position:relative;display:block}.ro-ng .ro-i{padding-right:30px}.ro-ng button{position:absolute;right:3px;top:3px;width:28px;height:30px;border:0;background:none;color:#59616a;display:grid;place-items:center;cursor:pointer}.ro-ng button:disabled{opacity:.35}.ro-ng svg{width:16px;height:16px;display:block}
.ro-mo2{background:#fdf6e0;border-radius:12px;padding:12px 14px;display:grid;gap:10px}.ro-mo2[hidden]{display:none}
.mon{--p:#f2c200;--mu:#59616a;--li:#e1dfd9;container-type:inline-size;display:grid;gap:12px;font-family:Roboto,sans-serif;font-size:14px;line-height:1.4;color:#15181b}.mon *{box-sizing:border-box}.mon p{margin:0}.mon [hidden]{display:none!important}
.mon i{color:#c4291c;font-style:normal}.mon-d b{font-weight:500}
#plDs{display:grid;gap:12px}.mon-r{display:grid;gap:12px;border:1px solid var(--li);border-radius:12px;padding:12px 14px 14px}.mon-r>*{min-width:0;margin:0!important}
.mon-t{display:flex;align-items:center;gap:8px;min-height:30px}.mon-t b{font-weight:600;color:var(--mu);font-variant-numeric:tabular-nums}.mon-ma{padding:3px 10px;border-radius:8px;background:#f1eee9;font-size:13px;color:#3c444c}.mon-t .ro-x{margin:0 -8px 0 auto}
.l1,.l2,.l3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;align-items:end}.l1>:first-child,.l2>:last-child{grid-column:span 2}.l3 .ro-pao{grid-template-columns:1fr 1fr;gap:8px}.mon .ro-i.n{text-align:left;padding:4px 8px 4px 12px}
.l1>*,.l2>*,.l3>*{display:block!important;min-width:0;margin:0!important;font-weight:400}.l1>*>span:first-child,.l2>*>span:first-child,.l3>*>span:first-child{display:block;font-weight:500;font-size:14px;margin-bottom:6px;color:#15181b}
.mon-can,.mon-han{margin-top:-5px!important}.mon-can{color:#c4291c;font-size:13px}.mon-can:empty,.mon-han:empty{display:none}
.mon-chan{display:flex;flex-wrap:wrap;align-items:center;gap:6px 18px;padding-top:11px;border-top:1px solid #efece6;font-size:13px;color:var(--mu)}.mon .mon-ap{display:inline-flex!important;align-items:center;gap:7px;margin:0;font-size:13px;font-weight:400;color:#15181b;cursor:pointer;white-space:nowrap}.mon .mon-ap{min-height:0!important;padding:0}.mon .mon-ap input{width:16px!important;height:16px!important;min-height:0!important;flex:none;margin:0;padding:0;accent-color:#15181b;cursor:pointer}
.ro-pao{display:grid;grid-template-columns:minmax(0,1fr) 92px;gap:8px}.mon-han{font-size:13px;color:var(--mu)}.mon-han b{font-weight:500;color:#15181b}
.anh-hg{display:flex;flex-wrap:wrap;gap:8px}td .anh-hg{margin-top:6px;gap:6px}.anh1{position:relative;display:block;width:56px;height:56px}td .anh1{width:40px;height:40px}.anh1 [data-xem]{display:block;width:100%;height:100%;padding:0;border:1px solid #e3e0da;border-radius:10px;overflow:hidden;background:#f5f4f0;cursor:zoom-in}.anh1 img{display:block;width:100%;height:100%;object-fit:cover}
.anh1 .anh-x{position:absolute;right:-6px;top:-6px;width:22px;height:22px;min-height:0;padding:0;border:2px solid #fff;border-radius:50%;background:#15181b;color:#fff;font:500 14px/1 Roboto,sans-serif;display:grid;place-items:center;cursor:pointer}
.mon .anh-them{position:relative;display:inline-flex!important;flex-direction:row;align-items:center;justify-content:center;gap:8px;height:56px;min-height:0;margin:0;padding:0 16px;border:1px dashed #cdd2d7;border-radius:10px;font-size:13.5px;font-weight:400;color:#59616a;cursor:pointer}.mon .anh-them:hover{border-color:#15181b;color:#15181b}.mon .anh-them:focus-within{outline:2px solid #f5c400;outline-offset:1px}.anh-them svg{width:18px;height:18px}.anh-them input{position:absolute;inset:0;width:100%!important;height:100%!important;opacity:0;cursor:pointer;font-size:0}
.anh-to{position:fixed;inset:0;z-index:500;background:rgba(0,0,0,.75);display:grid;place-items:center;cursor:zoom-out}.anh-to img{max-width:min(92vw,640px);max-height:88vh;border-radius:12px}
.noi{position:fixed;z-index:400;box-sizing:border-box;border:1px solid #e3e0da;border-radius:12px;background:#fff;box-shadow:0 10px 28px rgba(0,0,0,.16);font:400 14px Roboto,sans-serif;color:#15181b}.noi *{box-sizing:border-box}.noi button{border:0;background:none;font:400 14px Roboto,sans-serif;color:#15181b;cursor:pointer;border-radius:8px;min-height:0;margin:0}.noi button:hover{background:#f5f4f0}.noi button:focus-visible,.noi input:focus-visible{outline:2px solid #f5c400;outline-offset:-1px}
.noi-ds{max-width:calc(100vw - 16px);max-height:min(320px,calc(100vh - 16px));overflow:auto;padding:6px}.noi-ds button{display:block;width:100%;min-height:36px;padding:8px 10px;text-align:left;line-height:1.35}.noi-ds button+button{margin-top:2px}.noi-ds [aria-selected=true],.noi-ds [aria-selected=true]:hover{background:#fff3c9;font-weight:500}.noi-ds button:disabled{opacity:.45;cursor:default}
.noi-lich{display:flex;overflow:hidden;max-width:calc(100vw - 16px)}.noi .lich{width:276px;padding:10px}.noi .dau{display:grid;grid-template-columns:34px 1fr 76px 34px;gap:6px;margin-bottom:6px}.noi .dau>*{height:34px;padding:0}.noi .dau [data-l="-1"],.noi .dau [data-l="1"]{font-size:20px;line-height:1}.noi .dau [data-l=thang],.noi .nam{border:1px solid #dfe2e5;border-radius:8px;background:#fff;font:500 14px Roboto,sans-serif;text-align:center;color:#15181b;width:100%}
.noi .ngay{display:grid;grid-template-columns:repeat(7,1fr)}.noi .ngay span{display:grid;place-items:center;height:28px;font-size:12.5px;color:#59616a}.noi .ngay button{height:36px;padding:0;font-variant-numeric:tabular-nums}.noi .ngay .mo{color:#9aa1a8}.noi .ngay .nay{box-shadow:inset 0 0 0 1px #cdd2d7}.noi .on,.noi button.on:hover{background:#f5c400!important;font-weight:500;color:#15181b}.noi .thang{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;padding:6px 0;height:244px}
.noi .chan{display:flex;justify-content:space-between;margin-top:6px;padding-top:8px;border-top:1px solid #efece6}.noi .chan button{height:34px;padding:0 12px;font-weight:500}.noi .vien{border:1px solid #dfe2e5}.noi .cot{width:50px;height:348px;overflow:auto;border-left:1px solid #efece6;padding:6px 4px;scrollbar-width:none}.noi .cot button{display:block;width:100%;height:36px;padding:0}
.tt{position:relative}.tt-nut{display:block;text-align:left;cursor:pointer;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;padding-right:28px;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2359616a' stroke-width='2'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E") no-repeat right 8px center/16px}.tt-nut[aria-expanded=true]{border-color:var(--p);box-shadow:0 0 0 1px var(--p)}
.tt-ds{position:absolute;left:0;top:calc(100% + 4px);z-index:20;width:max(100%,220px);padding:6px;border:1px solid var(--li);border-radius:12px;background:#fff;box-shadow:0 10px 28px rgba(0,0,0,.16)}.tt-ds button{display:flex;align-items:center;gap:10px;width:100%;min-height:36px;padding:6px 10px;border:0;border-radius:8px;background:none;font:400 14px Roboto,sans-serif;color:#15181b;text-align:left;cursor:pointer}.tt-ds button:hover{background:#f5f4f0}.tt-ds button[aria-checked=true]{background:#fff3c9;font-weight:500}
.tt-ds i{flex:none;width:18px;height:18px;border:1px solid #cdd2d7;border-radius:5px;background:#fff}.tt-ds [aria-checked=true] i{border-color:#15181b;background:#15181b url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m5 12.5 4.5 4.5L19 7.5'/%3E%3C/svg%3E") center/14px no-repeat}
.mon-tong{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:14px 16px;border-radius:12px;background:#f5f4f0}.mon-tong span{display:block;font-size:13px;color:var(--mu)}.mon-tong b{display:block;font-size:24px;font-weight:700;line-height:1.3;font-variant-numeric:tabular-nums}
.mon .loi{border-color:#c4291c;box-shadow:0 0 0 1px #c4291c}.mon .ro-i:focus-visible,.mon button:focus-visible{outline:2px solid #f5c400;outline-offset:1px}
@container (max-width:480px){.mon-r{padding:10px 12px 12px}.l1,.l2,.l3{gap:10px 8px}.l2,.l3{grid-template-columns:repeat(2,minmax(0,1fr))}.l2>:last-child{grid-column:auto}.l3>:last-child{grid-column:1/-1}.l1>*>span:first-child,.l2>*>span:first-child,.l3>*>span:first-child{font-size:12.5px;letter-spacing:-.01em}.mon .ro-i{padding-left:10px}.mon .ro-ng .ro-i{padding-right:28px}.mon-chan{gap:9px 18px}.mon-chan>span{flex:1 0 100%}}
@media(max-width:767px){.mon{gap:8px;font-size:13px}#plDs{gap:8px}.mon-r{padding:8px 10px 9px!important;gap:8px!important;border-radius:10px}.mon .ro-i,.ro-ng .ro-i{height:32px;min-height:0;font-size:13px;border-radius:8px}.ro-ng button{top:1px;width:26px}.ro-ng svg{width:14px;height:14px}.l1,.l2,.l3{gap:8px!important}
.l1>*>span:first-child,.l2>*>span:first-child,.l3>*>span:first-child{font-size:12px!important;margin-bottom:3px}.mon-can,.mon-han{font-size:12px;margin-top:-3px!important}.mon-ma{font-size:11.5px}
.mon-chan{gap:6px 12px!important;padding-top:8px;font-size:12px}.mon-chan>span{flex:none!important}.mon .mon-ap{font-size:12px;gap:5px}.mon .mon-ap input{width:14px!important;height:14px!important}
.anh1{width:44px;height:44px}.mon .anh-them{height:32px;padding:0 12px;font-size:12.5px;gap:6px;border-radius:8px}.anh1~.anh-them{height:44px!important}.anh-them svg{width:15px;height:15px}.anh1 .anh-x{width:20px;height:20px}
#plThem{min-height:34px;height:34px;font-size:13px}.mon-tong{gap:8px;padding:7px 10px;border-radius:8px}.mon-tong>div{display:flex;align-items:baseline;gap:6px}.mon-tong span{font-size:12px}.mon-tong b{font-size:15px}.tt-ds button{min-height:32px;font-size:13px;padding:4px 8px}.khoi-con .mon-d{display:none}}
@media(max-width:767px){.ro-so{grid-template-columns:1fr 1fr;gap:10px}.ro-the{padding:14px}.ro-nut:not(.g)>.ro-b{flex:1 1 40%}.ro-nut>i{display:none}
 .ro-kieu{gap:6px}.ro-kieu button{flex-wrap:wrap;justify-content:space-between;align-content:flex-start;gap:8px;padding:9px;border-radius:12px}.ro-kieu .ki{width:30px;height:30px;border-radius:8px}.ro-kieu .ki svg{width:18px;height:18px}.ro-kieu .kt{order:3;flex:1 0 100%}.ro-kieu .kr{width:16px;height:16px}.ro-kieu b{font-size:13px}.ro-kieu small{font-size:11px;line-height:1.3}
 .ro-t thead{display:none}.ro-t,.ro-t tbody,.ro-t tfoot{display:block}.ro-t tr{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;padding:10px 0;border-bottom:1px solid #efece6}.ro-t td{display:flex;justify-content:flex-start;align-items:center;gap:8px;padding:0;border:0;text-align:left}.ro-t td[data-l]:not(:first-child)::before{flex:none;min-width:76px}.ro-t td:has(>.ro-nhan){align-items:flex-start}.ro-t td:has(>.ro-nhan)::before{padding-top:2px}.ro-t td:first-child{grid-column:1/-1;display:block;text-align:left}.ro-t td[data-l]:not(:first-child):before{content:attr(data-l);color:var(--mu);font-size:12.5px;text-align:left}.ro-t td[data-l^="Hạn"],.ro-t td[data-l="Tình trạng"],.ro-t td[data-l="Đang ở"],.ro-t td[data-l="Nhóm"],.ro-t tr:has(.ro-st) td,.ro-t td:has(.ro-st),.ro-t td:has(.ro-h){grid-column:1/-1}.ro-t tfoot tr{border:0;padding:8px}.ro-t tfoot td:not(:first-child){display:none}
 .ro-cuoi>span{width:100%}.ro-cuoi .ro-b{flex:1}.ro-toi{padding:14px}.ro-gl .ro-b{white-space:normal;text-align:left}}
.rom{display:grid;gap:12px}.rom .e{font-family:ui-monospace,Consolas,monospace;font-size:12.5px;word-break:break-all}
.rom-nav{display:flex;align-items:center;gap:8px}.rom-nav>b{flex:1;font-size:16px}.rom-nav>button:first-child,.rom-ic{display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;border:1px solid var(--li);border-radius:10px;background:#fff;color:var(--ink);font-size:20px}.rom-ic svg{width:18px;height:18px}.rom-nav .ro-3c{width:36px;height:36px}
.rom-dau{display:grid;gap:10px;padding:12px;border:1px solid var(--li);border-radius:14px;background:#fff}.rom-t{display:flex;gap:10px;align-items:center}.rom-t h1{font-size:15px;font-weight:600;line-height:1.3}.rom-t p{display:flex;gap:6px;align-items:center;margin-top:2px;color:var(--mu)}
.rom-hinh{flex:none;display:flex;align-items:center;justify-content:center;width:40px;height:40px;overflow:hidden;border-radius:10px;background:#fdf3cc;color:#15181b}.rom-hinh svg{width:20px;height:20px}.rom-hinh img{width:100%;height:100%;object-fit:cover}
.rom-so{display:grid;grid-template-columns:repeat(3,1fr);border-radius:10px;background:var(--ne)}.rom-so>div{padding:7px 0;text-align:center}.rom-so>div+div{border-left:1px solid var(--li)}.rom-so b{display:block;font-size:17px;line-height:1.2}.rom-so small{color:var(--mu);font-size:12px}
.rom-nhan summary{font-size:13px;color:var(--mu);cursor:pointer}.rom-nhan>div{margin-top:6px}.rom-nhan>div *{font-size:12.5px!important}.rom-phu{font-size:12.5px;color:var(--mu)}.rom-phu b{color:var(--ink);font-weight:500}
.rom-lam{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.rom-lam button{min-height:40px;padding:6px;border:1px solid var(--li);border-radius:10px;background:#fff;font-size:13px;font-weight:500;line-height:1.2}.rom-lam button:first-child{background:var(--p);border-color:var(--p)}
.rom-tabs{position:sticky;top:0;z-index:5;display:flex;gap:4px;padding:4px;border-radius:12px;background:#ebe9e3}.rom-tabs button{flex:1 1 0;min-width:0;padding:8px 2px;border-radius:9px;font-size:13px;color:var(--mu);white-space:nowrap}.rom-tabs [aria-selected=true]{background:#fff;color:var(--ink);font-weight:600;box-shadow:0 1px 2px rgba(0,0,0,.08)}
.rom-than{gap:10px}.rom-than h3{margin-top:4px;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--mu)}.rom-than dl>div{display:grid;grid-template-columns:110px 1fr;gap:8px;padding:7px 0;border-bottom:1px dashed var(--li)}.rom-than dt{color:var(--mu)}.rom-than dd{min-width:0;word-break:break-word}
.rom-xem summary{margin-top:6px;padding:10px 12px;border:1px solid var(--li);border-radius:10px;font-weight:500;cursor:pointer}.rom-xem[open] summary{margin-bottom:4px}.rom-ls,.rom-px,.rom-cung{display:grid}.rom-ls li{display:flex;gap:10px;padding:8px 0;border-bottom:1px dashed var(--li)}.rom-ls i{flex:none;width:8px;height:8px;margin-top:6px;border-radius:50%}.rom-ls b{display:block;font-weight:400}.rom-ls small,.rom-px small{display:block;color:var(--mu);font-size:12px}
.rom-px button,.rom-cung button{display:flex;align-items:center;gap:8px;width:100%;padding:9px 0;border-bottom:1px dashed var(--li);text-align:left}.rom-px button>span{flex:1;min-width:0}.rom-px b{font-weight:500}.rom-cung .e{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.rom-cung .nay{background:var(--ne);border-radius:8px;padding-inline:6px}
.mon-tom{display:none}@media(max-width:767px){.mon-t{display:flex;align-items:center;gap:8px}.mon-tom{display:grid;flex:1;min-width:0;padding:2px 22px 2px 0;border:0;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%236B7280' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E") right center/16px no-repeat;text-align:left;line-height:1.3;color:inherit;font:inherit}.mon-tom[aria-expanded=true]{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%236B7280' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 15l6-6 6 6'/%3E%3C/svg%3E")}.mon-tom b{font-weight:500;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.mon-tom span{font-size:12px;color:var(--mu);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.mon-tom em{font-style:normal;color:#c4291c}
.mon-r.gon>:not(.mon-t){display:none!important}.mon-r.gon:has(.loi)>:not(.mon-t){display:revert!important}.mon-r.gon .mon-t{margin:0}.mon-r.gon .mon-ma{display:none}.mon-tom::after{content:'';position:absolute}.mon-r .mon-tom[aria-expanded=true] span{display:none}}
`;document.head.append(st);
window.RO={toi,hang,nhanHT,anhNho,ganTich,hoi,traLe,leKe,chonSP,taoVC,dsMon,nutKieu,hinhKieu,themDong,thieuMon,nhanHan,tongMon:()=>tong(M?.pl()||[]),dongMoi,quetNhom,sau,trang,menu,bangMon,roi,canh,nut,trangThai,ds:()=>S.ro,tong,ngoai,mon,dong:dongHop,tenMon,KV,TT,SP,MAU,kieu,dat,quet,tieuDe,banner,baoRo,maXem,nhap,epcMoi,cu:()=>cu,tenQuet,spNhom};
})();
