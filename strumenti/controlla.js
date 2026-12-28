// Controllo da lanciare prima di pubblicare: node strumenti/controlla.js
const R=__dirname+'/..',fs=require('fs'),h=fs.readFileSync(R+'/index.html','utf8'),err=[];
const T=new Function(h.match(/const TITOLI=\[[\s\S]*?\n\];/)[0]+'return TITOLI')();
T.forEach((t,i)=>{const n=t.titolo||'riga '+(i+1),e=m=>err.push(n+': '+m);
 for(const k of['titolo','info','link'])if(!t[k])e('manca '+k);
 if(t.data===undefined||(t.data&&!/^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/.test(t.data)))e('data non valida');
 if(t.post&&!/^\d{4}-\d\d-\d\d(T\d\d:\d\d)?$/.test(t.post))e('post non valido');
 if(/amazon\.it/.test(t.link)&&!/tag=paginafaceb0e-21/.test(t.link))e('manca il tag affiliato');
 if(t.img&&!fs.existsSync(R+'/cover/'+t.img))e('manca cover/'+t.img)});
const S=T.map(t=>t.titolo.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,''));
S.forEach((k,i)=>{if(S.indexOf(k)!==i)err.push(T[i].titolo+': titolo doppio')});
if(process.argv[2]==='link')T.forEach((t,i)=>console.log(t.titolo+'  https://achillemazziotti-eng.github.io/4kcollectionitalia-media/?t='+S[i]));
console.log(err.length?err.join('\n'):T.length+' titoli, tutto ok');process.exit(err.length?1:0);
