import { simulateLoan } from '/Users/okazakimitsuruakira/Documents/my_project/loan-calc-web/js/calc.js';
const P=35000000, M=420;
const path=[{fromMonth:1,annual:.0139},{fromMonth:13,annual:.018},{fromMonth:25,annual:.024},{fromMonth:61,annual:.03},{fromMonth:121,annual:.035}];
const plan=simulateLoan({principal:P,months:M,rates:[{fromMonth:1,annual:.03}]});
const v=simulateLoan({principal:P,months:M,rates:path,fiveYearRule:true});
const f=simulateLoan({principal:P,months:M,rates:[{fromMonth:1,annual:.0381}]});
console.log(Object.keys(v.rows[0]));
console.log('plan',plan.rows[0].payment,'flat',f.rows[0].payment, 'summary', v.summary);
let cum=0;
for(let y=1;y<=12;y++){const r=v.rows[(y-1)*12]; const end=v.rows[y*12-1]; let yp=0,yi=0,yr=0; for(let m=(y-1)*12;m<y*12;m++){yp+=v.rows[m].payment;yi+=v.rows[m].interest;yr+=v.rows[m].principal;}
 cum+= (plan.rows[0].payment-r.payment)*12;
 console.log(y, (r.rate??'').toString(), r.payment, r.interest, r.principal, end.balance, 'unpaid',end.unpaidInterest, 'yearInt',yi,'yearPrin',yr,'cumgap',cum);}
