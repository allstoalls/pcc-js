'use t2 static'
// Stable scalar package facade over the canonical shared implementations.
import {truncNumber as trunc,floorNumber as floor} from './number_math.ts'
import {numberRadixText as radixText} from './number_radix.ts'
export function truncNumber(value:number):number {return trunc(value)}
export function floorNumber(value:number):number {return floor(value)}
export function numberRadixText(value:number,radix:number):string {return radixText(value,radix)}
import {utf16Units} from './text_units.ts'
export function utf16Length(value:string):number {return utf16Units(value).length}
