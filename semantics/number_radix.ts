'use t2 static'
// Source re-expression of V8's binary64 radix conversion, with numeric digit
// storage instead of its native character buffer. See LICENSE.v8-number-radix.
// Reference: nodejs/node v22.22.3, deps/v8/src/numbers/conversions.cc.
declare function scalarAtIntrinsic(text:string,index:number):string
declare function jsFaultIntrinsic(message:string):never
const alphabet='0123456789abcdefghijklmnopqrstuvwxyz'
const minimum=5e-324

/** Half the upward binary64 spacing, clamped to the least subnormal. The
 * normalization uses exact powers of two and never calls a host math library. */
function halfSpacing(value:number):number {
 let magnitude=value,scale=1
 while(magnitude>=2){magnitude/=2;scale*=2}
 while(magnitude<1){magnitude*=2;scale/=2}
 const half=scale/9007199254740992
 return half===0?minimum:half
}
export function numberRadixText(input:number,radix:number):string {
 if(radix<2||radix>36||radix%1!==0)jsFaultIntrinsic('t2p: invalid internal radix')
 if(input!==input)return 'NaN'
 if(input===1/0)return 'Infinity'
 if(input===-1/0)return '-Infinity'
 if(input===0)return '0'
 const negative=input<0,value=negative?-input:input
 let integer=value-value%1,fraction=value-integer
 let tolerance=halfSpacing(value)
 let digits:number[]=[]
 if(fraction>=tolerance){
  for(;;){
   fraction*=radix;tolerance*=radix
   const digit=fraction-fraction%1
   digits.push(digit);fraction-=digit
   if((fraction>0.5||(fraction===0.5&&digit%2!==0))&&fraction+tolerance>1){
    let kept=digits.length
    while(kept>0&&digits[kept-1]+1>=radix)kept--
    if(kept===0){integer+=1;digits=[]}
    else {
     digits[kept-1]+=1
     while(digits.length>kept)digits.pop()
    }
    break
   }
   if(fraction<tolerance)break
   if(digits.length>1100)jsFaultIntrinsic('t2p: binary64 radix fraction exceeded its bound')
  }
 }
 // Beyond the significand's exact integer range, V8 retains scaled leading
 // digits and explicit zero suffixes rather than inventing low integer bits.
 let out=''
 while(integer/radix>=9007199254740992){integer/=radix;out='0'+out}
 for(;;){
  const remainder=integer%radix,digit=remainder-remainder%1
  out=scalarAtIntrinsic(alphabet,digit)+out
  integer=(integer-remainder)/radix
  if(integer<=0)break
 }
 if(digits.length!==0){
  out+='.'
  for(let i=0;i<digits.length;i++)out+=scalarAtIntrinsic(alphabet,digits[i])
 }
 return negative?'-'+out:out
}
