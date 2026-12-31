// The day of the release, as one setting: node -r day.cjs, with DAY=2026-12-31. Without DAY it is today, in UTC. Only "now" changes; a date that is given stays. Code Apache 2.0
const T = process.env.DAY, D = Date
if (T && !/^\d{4}-\d\d-\d\d$/.test(T)) throw new Error('DAY is like 2026-12-31')
if (T) globalThis.Date = class extends D { constructor(...a) { a.length ? super(...a) : super(T + 'T12:00:00Z') } static now() { return new D(T + 'T12:00:00Z').getTime() } }
