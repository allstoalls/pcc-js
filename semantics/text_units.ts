'use t2 static'
// Shared JS numeric UTF-16 views; the portable intrinsic retains scalar validity.
declare function utf16UnitsIntrinsic(value:string):number[]
declare function utf16StringIntrinsic(value:number[],low:number,high:number):string
export function utf16Units(value:string):number[] {return utf16UnitsIntrinsic(value)}
export function utf16String(value:number[],low:number,high:number):string {return utf16StringIntrinsic(value,low,high)}
