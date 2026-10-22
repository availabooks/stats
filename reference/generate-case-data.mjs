// Generates the Ridgeline Coffee Co. case data used in every chapter.
// Run from the book folder: node reference/generate-case-data.mjs
// Output: reference/case-data/*.csv. The seed is fixed, so the files come out the same every time.
// The effects planted here (see case.md) are the "right answers" later chapters find.
import fs from "fs"
import path from "path"
import { fileURLToPath } from "url"

const outDir = path.join(path.dirname(fileURLToPath(import.meta.url)), "case-data")
fs.mkdirSync(outDir, { recursive: true })

// deterministic pseudo-random numbers (mulberry32)
let seed = 20260822
const rand = () => {
  seed = (seed + 0x6d2b79f5) | 0
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed)
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296
}
const normal = (mean = 0, sd = 1) => mean + sd * Math.sqrt(-2 * Math.log(1 - rand())) * Math.cos(2 * Math.PI * rand())
const pick = (list) => list[Math.floor(rand() * list.length)]
const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x))
const round = (x, places = 0) => Number(x.toFixed(places))
const poisson = (lambda) => { let k = 0, p = 1; const l = Math.exp(-lambda); do { k++; p *= rand() } while (p > l); return k - 1 }

const writeCsv = (name, rows) => {
  const cols = Object.keys(rows[0])
  const cell = (v) => (/[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : v)
  const text = [cols.join(","), ...rows.map(r => cols.map(c => cell(r[c] ?? "")).join(","))].join("\n") + "\n"
  fs.writeFileSync(path.join(outDir, name), text)
  console.log(`${name}: ${rows.length} rows`)
}

// ---- stores -------------------------------------------------------------
// region effects: Metro is busiest with the longest waits; Mountain is quietest with the happiest customers
const regions = {
  Metro: { traffic: 1.25, wait: 6.5, satisfaction: -0.4, temp: 0 },
  Suburban: { traffic: 1.0, wait: 4.5, satisfaction: 0, temp: 2 },
  Mountain: { traffic: 0.8, wait: 3.5, satisfaction: 0.4, temp: -12 },
}
const storeSpecs = [
  ["Downtown", "Metro", 2014, 48, "No"], ["University", "Metro", 2016, 60, "No"],
  ["Riverside", "Metro", 2018, 40, "Yes"], ["Old Town", "Metro", 2021, 32, "No"],
  ["Maple Grove", "Suburban", 2015, 36, "Yes"], ["Lakeside", "Suburban", 2017, 44, "Yes"],
  ["Westfield", "Suburban", 2019, 30, "Yes"], ["Cedar Park", "Suburban", 2022, 28, "No"],
  ["Pine Ridge", "Mountain", 2013, 34, "No"], ["Summit", "Mountain", 2016, 26, "Yes"],
  ["Aspen Falls", "Mountain", 2020, 30, "No"], ["Timberline", "Mountain", 2023, 24, "Yes"],
]
const stores = storeSpecs.map(([name, region, openedYear, seats, driveThru], i) => ({
  store_id: `S${String(i + 1).padStart(2, "0")}`, store_name: name, region, opened_year: openedYear, seats, drive_thru: driveThru,
}))

// ---- daily sales, all of 2025 ---------------------------------------------
// planted: promo days lift transactions ~10%; weekends busier; drive-thru stores ~15% busier;
// winter busier than summer; each degree above 65°F trims traffic a little
const dayFactor = [1.15, 0.95, 0.97, 0.98, 1.0, 1.08, 1.2] // Sun..Sat
const dailySales = []
for (const s of stores) {
  const base = 310 * regions[s.region].traffic * (s.drive_thru === "Yes" ? 1.15 : 1) * (1 + (s.seats - 36) / 200)
  for (let d = new Date("2025-01-01T12:00:00Z"); d.getUTCFullYear() === 2025; d.setUTCDate(d.getUTCDate() + 1)) {
    const dayOfYear = Math.floor((d - new Date("2025-01-01T12:00:00Z")) / 86400000)
    const season = 1 + 0.08 * Math.cos((2 * Math.PI * (dayOfYear - 15)) / 365)
    const temp = round(60 + regions[s.region].temp - 22 * Math.cos((2 * Math.PI * (dayOfYear - 15)) / 365) + normal(0, 6))
    const promo = rand() < 0.15 ? "Yes" : "No"
    const heat = 1 - 0.004 * Math.max(0, temp - 65)
    const transactions = Math.max(40, Math.round(base * dayFactor[d.getUTCDay()] * season * heat * (promo === "Yes" ? 1.1 : 1) * normal(1, 0.07)))
    const avgTicket = round(clamp(normal(7.25, 0.35) - (promo === "Yes" ? 0.3 : 0), 5.5, 9), 2)
    dailySales.push({
      date: d.toISOString().slice(0, 10),
      day_of_week: d.toLocaleDateString("en-US", { weekday: "short", timeZone: "UTC" }),
      store_id: s.store_id, promo_day: promo, high_temp_f: temp, transactions, avg_ticket: avgTicket,
      revenue: round(transactions * avgTicket, 2),
    })
  }
}

// ---- customer survey -----------------------------------------------------
// planted: satisfaction falls ~0.3 points per minute of waiting and differs by region;
// loyalty members visit more often; mobile orders wait less
const survey = []
for (let i = 1; i <= 600; i++) {
  const s = pick(stores)
  const reg = regions[s.region]
  const orderTypes = s.drive_thru === "Yes" ? ["Counter", "Counter", "Mobile", "Drive-thru", "Drive-thru"] : ["Counter", "Counter", "Counter", "Mobile"]
  const orderType = pick(orderTypes)
  const loyalty = rand() < 0.42 ? "Yes" : "No"
  const age = Math.round(clamp(normal(36, 13), 18, 79))
  const wait = round(clamp(normal(reg.wait * (orderType === "Mobile" ? 0.55 : 1), 2), 0.5, 18), 1)
  const satisfaction = Math.round(clamp(normal(9.1 + reg.satisfaction - 0.3 * wait, 1.1), 1, 10))
  const visits = clamp(poisson(loyalty === "Yes" ? 4.2 : 1.8), 0, 14)
  const spend = round(clamp(normal(8.4 + (age < 30 ? -0.8 : 0) + (loyalty === "Yes" ? 0.6 : 0), 2.6), 2.25, 24), 2)
  const recommend = rand() < clamp((satisfaction - 3) / 7, 0.05, 0.97) ? "Yes" : "No"
  const day = 1 + Math.floor(rand() * 365)
  const visitDate = new Date(Date.UTC(2025, 0, day)).toISOString().slice(0, 10)
  survey.push({
    response_id: `R${String(i).padStart(4, "0")}`, visit_date: visitDate, store_id: s.store_id, age,
    loyalty_member: loyalty, visits_per_week: visits, order_type: orderType, wait_minutes: wait,
    satisfaction, spend, would_recommend: recommend,
  })
}

// a messy copy for the data-preparation chapter: blanks, inconsistent text, "$" amounts, duplicates
const surveyRaw = survey.map(r => {
  const x = { ...r }
  if (rand() < 0.04) x.age = ""
  if (rand() < 0.06) x.loyalty_member = pick(r.loyalty_member === "Yes" ? ["yes", "Y", " Yes", "YES"] : ["no", "N", "No "])
  if (rand() < 0.05) x.spend = `$${r.spend.toFixed(2)}`
  if (rand() < 0.03) x.order_type = r.order_type.toLowerCase()
  if (rand() < 0.02) x.wait_minutes = ""
  return x
})
for (const i of [57, 212, 488]) surveyRaw.splice(i + 1, 0, { ...surveyRaw[i] })

// ---- staff ---------------------------------------------------------------
// planted: completing barista training raises the average customer rating ~0.3 points
const firstNames = ["Alex", "Bri", "Carlos", "Dana", "Eli", "Fatima", "Grace", "Hector", "Imani", "Jae", "Kai", "Lena", "Marco", "Nia", "Omar", "Priya", "Quinn", "Rosa", "Sam", "Tariq", "Uma", "Victor", "Wen", "Yara", "Zoe"]
const lastInitials = "ABCDEFGHJKLMNPRSTVWY"
const staff = []
let empNo = 1
for (const s of stores) {
  const headcount = 7 + Math.floor(rand() * 5)
  for (let j = 0; j < headcount; j++) {
    const role = j === 0 ? "Manager" : j <= 2 ? "Shift Lead" : "Barista"
    const tenure = Math.round(clamp(role === "Manager" ? normal(52, 18) : role === "Shift Lead" ? normal(30, 12) : Math.abs(normal(0, 14)) + 1, 1, 120))
    const trained = rand() < (role === "Barista" ? 0.5 : 0.85) ? "Yes" : "No"
    const wage = round({ Manager: 24, "Shift Lead": 18.5, Barista: 15 }[role] + tenure * 0.03 + normal(0, 0.6), 2)
    const hours = Math.round(clamp(role === "Barista" ? normal(24, 8) : normal(38, 3), 8, 45))
    const rating = round(clamp(normal(4.05 + (trained === "Yes" ? 0.3 : 0) + Math.min(tenure, 36) * 0.004, 0.25), 2.5, 5), 1)
    staff.push({
      employee_id: `E${String(empNo++).padStart(3, "0")}`, name: `${pick(firstNames)} ${pick([...lastInitials])}.`, store_id: s.store_id,
      role, tenure_months: tenure, completed_training: trained, hours_per_week: hours, hourly_wage: wage, customer_rating: rating,
    })
  }
}

// ---- mobile coupon A/B test ----------------------------------------------
// planted: the coupon group spends ~$3 more and makes ~0.4 more visits over the next 30 days
const couponTest = []
for (let i = 1; i <= 1000; i++) {
  const group = rand() < 0.5 ? "Control" : "Coupon"
  const redeemed = group === "Coupon" ? (rand() < 0.34 ? "Yes" : "No") : "No"
  const visits = poisson(group === "Coupon" ? 3.3 : 2.9)
  const spend = round(Math.max(0, visits * normal(7.4, 1.2) + (group === "Coupon" ? normal(0.5, 1) : 0)), 2)
  couponTest.push({ customer_id: `C${String(i).padStart(4, "0")}`, group, redeemed, visits_next_30: visits, spend_next_30: spend })
}

writeCsv("stores.csv", stores)
writeCsv("daily_sales.csv", dailySales)
writeCsv("survey.csv", survey)
writeCsv("survey_raw.csv", surveyRaw)
writeCsv("staff.csv", staff)
writeCsv("coupon_test.csv", couponTest)
