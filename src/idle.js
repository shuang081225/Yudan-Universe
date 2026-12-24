const fs=require('fs'),src=fs.readFileSync('src'),W=784
const bg=new Uint8Array(src.length/4),stack=[0];while(stack.length){let n=stack.pop();if(n<0||n>=bg.length||bg[n]||src[4*n]+src[4*n+1]+src[4*n+2]>=56)continue;bg[n]=1;stack.push(n+1,n-1,n+634,n-634)}
const smooth=t=>t<=0?0:t>=1?1:t*t*(3-2*t)
const breath=t=>{t=(t+1)%1;return smooth(t<.426?t/.426:(1-t)/.574)}
for(let i=0;i<80;i++){
 let t=i/80,h=breath(t),b=breath(t+.044),f=breath(t-.062),out=Buffer.alloc(W*W*4)
 for(let Y=0;Y<W;Y++)for(let X=0;X<W;X++){
 let x=X-76,y=Y+234,r=Math.abs(x-316)
 let z=y+Math.round(23*h), arm=smooth((r-207)/70)*smooth((z-634)/60)*smooth((855-z)/66)
 let lift=23*h*(1-smooth((z-674)/251))+arm*(19*f-5*h)+6*b*smooth((z-724)/100)*(1-smooth((z-824)/89))
 let v=y+Math.round(lift)
 let spread=11*b*smooth((v-620)/117)*(1-smooth((v-771)/149))
 let u=x-Math.sign(x-316)*Math.round(spread*smooth((r-65)/137)+arm*8*f)
 if(u<0||u>=634)continue
 let k=4*(634*v+u),j=4*(W*Y+X)
 if(bg[k/4])continue
 out.writeUInt32LE(src.readUInt32LE(k),j)
 }
 fs.writeSync(1,out)
}
