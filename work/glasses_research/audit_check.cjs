const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync('outputs/app_discovery/智能眼镜应用适配评估与生态研究.html','utf8'),code=html.split('<script>')[1].split('</script>')[0],els={};let blob;
const el=id=>els[id]??={value:({hardware:'3',scope:'detailed'})[id]||'',innerHTML:'',textContent:'',addEventListener(){},insertAdjacentHTML(){}};
const ctx={document:{getElementById:el,createElement:()=>({click(){}})},Blob,URL:{createObjectURL(b){blob=b;return 'x'},revokeObjectURL(){}},setTimeout(){},console};vm.createContext(ctx);const run=x=>vm.runInContext(x,ctx);run(code);
assert(el('count').textContent.includes('控制器'));assert(!el('body').innerHTML.includes('undefined'));
for(const id of ['reading','video','infra','game'])assert.equal(run(`P.${id}.grades[3]`),'C');
assert.equal(run('P.caption.grades[0]'),'D');
run("$('scope').value='all';render()");const total=run('filtered.length');
for(const eco of ['iOS / watchOS','微信小程序','Web / Product Hunt']){el('eco').value=eco;run('render()');console.log(eco,run('filtered.length'));}
el('eco').value='';el('q').value='';run("render();$('export').onclick()");
blob.text().then(t=>{assert(t.includes('全彩600×800评级'));assert.equal(t.split('\r\n').length,total+1);console.log('PASS: fourth-form default, 4 corrections, complete CSV, total',total)});
for(let hw=0;hw<4;hw++){el('hardware').value=String(hw);el('q').value='';run('render()');assert(!el('body').innerHTML.includes('undefined'));}
for(const id of ['reading','video','infra','game']){run(`$('hardware').value='3';$('q').value='';filtered=DATA.filter(r=>r.profile==='${id}');`);assert(run('filtered.length')>0);}
assert.equal((el('matrixbody').innerHTML.match(/<tr>/g)||[]).length,37);
