'use t2 static'
// Shared finite/IEEE rounding helpers, independent of the JS object realm.
function finite(n: number): boolean {
  return n === n && n !== 1 / 0 && n !== -1 / 0
}
export function truncNumber(n: number): number {
  if (!finite(n) || n === 0) return n
  const t = n - n % 1
  if (t === 0 && n < 0) return -0
  return t
}
export function floorNumber(n: number): number {
  if (!finite(n) || n === 0) return n
  const t = n - n % 1
  if (n < 0 && t !== n) return t - 1
  if (t === 0 && n < 0) return -0
  return t
}
