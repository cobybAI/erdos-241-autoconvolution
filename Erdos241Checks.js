// Node.js, no dependencies. Small exact instances, not proof of asymptotics.
"use strict";
const ok = (v,s)=>{if(!v)throw Error(s)};
const add=(m,k)=>m.set(k,1+(m.get(k)||0));
const sum=xs=>xs.reduce((a,b)=>a+b,0);
const get=(m,k)=>m.get(k)||0;
function B(A){
 const S=new Set();
 for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++)for(let k=j;k<A.length;k++){
   let t=A[i]+A[j]+A[k];if(S.has(t))return false;S.add(t)
 }return true
}
function verify(A){
 const n=A.length, r=new Map(),h=new Map(),R=new Map();
 for(let a of A)for(let b of A){
  add(r,a-b);
  for(let c of A){
   add(h,a+b-c);
   for(let d of A)add(R,a+b-c-d)
  }
 }
 for(let [x,v] of h)ok(A.includes(x)?v===2*n-1:v<=2,"mixed");
 for(let [t,v] of R)ok(t===0?v===2*n*n-n:r.has(t)?v===4*n-4:v<=2*n,"R");
 ok(sum([...h.values()].map(x=>x*x))===6*n**3-9*n*n+4*n,"sixth");
 for(let q=1;q<=15;q++){
   let E=0, z=0;
   for(let [t,v] of R)if(t%q===0)E+=v;
   for(let [t,v] of r)if(t%q===0)z+=v;
   ok(z*z<=E,"same class energy");
   ok(E*q>=n**4,"trivial character")
 }
 // Constant Fourier coefficient of (U+iHU)^3=1 after integration.
 // Numerators of U, positive-frequency part P(U), and negative part.
 let third=0, hsq=0;
 for(let [a,x] of r)for(let [b,y] of r){
   let p=x*y*get(r,-a-b);
   third+=p;hsq-=p*Math.sign(a)*Math.sign(b)
 }
 ok(third-3*hsq===n**3,"Hilbert identity")
}
let count=0;
for(let mask=1;mask<2**15;mask++){
 let A=Array.from({length:15},(_,i)=>i+1).filter(a=>mask>>(a-1)&1);
 if(B(A)){count++;verify(A)}
}
console.log("B3 sets tested in [1,15]",count);
for(let A of [[1,4,11,20,37],[1,4,11,20,35],[1,2,11,12]])console.log(A,B(A));
const beta=.5746396071515196,c=Math.cbrt(2/beta);
console.log("Numerical illustrations only",{c,modular:2/beta,logCoefficient:4*Math.sqrt(2/beta)/(9*Math.PI*Math.sqrt(3)),minorIfRounded:6-2*.45133/beta});
for(let b of [4/3*36**(1/3)*c,4/3*2**(1/3)*c*c]){
 let t=(2*b/3)**.6;console.log("Gemini coefficient",c*(t+b*t**(-2/3))/3);
}
