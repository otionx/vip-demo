// Code tests for the layout area parser and unit conversion. Run: node tests/parser.test.js
// The functions are taken straight from index.html, so this tests the shipped code.
const fs=require('fs'),path=require('path'),vm=require('vm');
const html=fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8');
const a=html.indexOf('const SQFT_PER_SQYD='),b=html.indexOf('async function rlRead(');
if(a<0||b<0){console.log('FAIL could not find the parser in index.html');process.exit(1)}
const pre="const uv=v=>/^\\d+$/.test(v)?+v:v;const rlTok=t=>String(t||'').toUpperCase().replace(/[^A-Z0-9.\\-'\"\\/]/g,'');";
const ctx={};vm.createContext(ctx);vm.runInContext(pre+html.slice(a,b)+';this.api={rlParse,rlAreas,areaConv,rlTok,punit};',ctx);
const {rlParse,areaConv,rlTok,punit}=ctx.api;
// tokens as the OCR step produces them: one word each, left to right on a line
const tk=(words,line=0)=>words.map((w,i)=>({t:rlTok(w),o:w,cx:100+i*60,cy:100+line*40,h:20,c:90}));
const P=(...lines)=>rlParse(lines.flatMap((l,i)=>tk(l.split(' '),i)));
let pass=0,fail=0;const ok=(name,cond,got)=>{if(cond){pass++;console.log('PASS',name)}else{fail++;console.log('FAIL',name,'-> got',JSON.stringify(got))}};
const is=(name,r,num,state,val,unit)=>ok(name,r.num===num&&r.ar.state===state&&r.ar.val===val&&r.ar.unit===unit,r);

// joined and split square-yard labels
is('joined 100SY',P('17','100SY'),17,'ok',100,'sqyd');
is('split 100 SY',P('17','100 SY'),17,'ok',100,'sqyd');
is('split 100 SQ YD',P('17','100 SQ YD'),17,'ok',100,'sqyd');
is('joined 100SQ.YDS',P('17','100SQ.YDS'),17,'ok',100,'sqyd');
is('split 100 SQ.YDS',P('17','100 SQ.YDS'),17,'ok',100,'sqyd');
is('split 100 S.Y',P('17','100 S.Y'),17,'ok',100,'sqyd');
is('split 100 SQ YARDS',P('17','100 SQ YARDS'),17,'ok',100,'sqyd');
is('split 100 GAJ',P('17','100 GAJ'),17,'ok',100,'sqyd');
is('decimal 166.67 SY',P('17','166.67 SY'),17,'ok',166.67,'sqyd');
// joined and split square-foot labels
is('joined 900SFT',P('17','900SFT'),17,'ok',900,'sqft');
is('split 900 SFT',P('17','900 SFT'),17,'ok',900,'sqft');
is('split 900 SQ FT',P('17','900 SQ FT'),17,'ok',900,'sqft');
is('joined 900SQ.FT',P('17','900SQ.FT'),17,'ok',900,'sqft');
is('split 900 SQFT',P('17','900 SQFT'),17,'ok',900,'sqft');
is('split 900 S.F',P('17','900 S.F'),17,'ok',900,'sqft');
is('split 900 SQ FEET',P('17','900 SQ FEET'),17,'ok',900,'sqft');
is('area before number on the same line',P('900 SFT 17'),17,'ok',900,'sqft');
// the source text is retained
ok('source text kept',P('17','900 SFT').ar.raw==='900 SFT',P('17','900 SFT').ar);
ok('source text kept, joined',P('17','100SY').ar.raw==='100SY',P('17','100SY').ar);
// not enough to decide: stays in review
is('SQ alone, split',P('17','100 SQ'),17,'nounit',100,null);
is('SQ alone, joined',P('17','100SQ'),17,'nounit',100,null);
is('missing unit',P('17','100'),17,'nounit',100,null);
is('half label YD alone',P('17','100 YD'),17,'nounit',100,null);
is('half label FT alone',P('17','900 FT'),17,'nounit',900,null);
is('no size printed',P('17'),17,'none',null,null);
is('SQ then an unrelated word',P('17','100 SQ ROAD'),17,'nounit',100,null);
// conflicting labels
is('conflict 100 SY and 950 SFT',P('17','100 SY','950 SFT'),17,'conflict',null,null);
is('agreeing labels 100 SY and 900 SFT',P('17','100 SY','900 SFT'),17,'ok',100,'sqyd');
// conversion: 1 sq.yd = 9 sq.ft, rounded once to two decimals
const eq=(n,g,w)=>ok(n,g===w,g);
eq('100 sq.yd -> sq.yd',areaConv(100,'sqyd','sqyd'),100);
eq('900 sq.ft -> sq.yd',areaConv(900,'sqft','sqyd'),100);
eq('100 sq.yd -> sq.ft',areaConv(100,'sqyd','sqft'),900);
eq('900 sq.ft -> sq.ft',areaConv(900,'sqft','sqft'),900);
eq('1000 sq.ft -> sq.yd rounds once',areaConv(1000,'sqft','sqyd'),111.11);
eq('166.67 sq.yd -> sq.ft',areaConv(166.67,'sqyd','sqft'),1500.03);
eq('unknown unit gives nothing',areaConv(100,null,'sqyd'),null);
eq('zero gives nothing',areaConv(0,'sqyd','sqyd'),null);
eq('project unit sq.yd',punit({unit:'sq.yd'}),'sqyd');
eq('project unit sq.ft',punit({unit:'sq.ft'}),'sqft');
// idempotent: converting from the retained source any number of times gives the same saved area
{const src=P('17','900 SFT').ar;let v;for(let i=0;i<5;i++)v=areaConv(src.val,src.unit,'sqyd');eq('re-import x5 in a sq.yd project',v,100)}
{const src=P('17','100SY').ar;let v;for(let i=0;i<5;i++)v=areaConv(src.val,src.unit,'sqft');eq('re-import x5 in a sq.ft project',v,900)}
// pricing arithmetic used by the app: area x rate, area x extra rate
{const area=areaConv(900,'sqft','sqyd');eq('base price 900 SFT at 12,000 per sq.yd',area*12000,1200000);eq('extra 900 SFT at 500 per sq.yd',area*500,50000)}
{const area=areaConv(100,'sqyd','sqyd');eq('base price 100 SY at 12,000 per sq.yd',area*12000,1200000);eq('extra 100 SY at 500 per sq.yd',area*500,50000)}
console.log('\nparser tests:',pass,'passed,',fail,'failed');process.exit(fail?1:0);
