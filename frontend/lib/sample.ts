export const metrics = [
  { label: "ADE signals", value: "428", delta: "+12%", tone: "text-risk" },
  { label: "High-risk polypharmacy", value: "73", delta: "+5%", tone: "text-signal" },
  { label: "Beers alerts", value: "119", delta: "-3%", tone: "text-clinical" },
  { label: "LLM safety score", value: "91.4", delta: "+2.1", tone: "text-clinical" }
];

export const signals = [
  { drug: "Warfarin + Amiodarone", severity: "Major", cases: 34, action: "INR monitoring review" },
  { drug: "Diazepam", severity: "High", cases: 21, action: "Geriatric deprescribing queue" },
  { drug: "Simvastatin + Clarithromycin", severity: "Contraindicated", cases: 7, action: "Immediate medication safety review" },
  { drug: "Amitriptyline", severity: "High", cases: 18, action: "Anticholinergic burden intervention" }
];

export const trend = [
  { month: "Jan", ade: 51, poly: 22, beers: 18 },
  { month: "Feb", ade: 58, poly: 27, beers: 20 },
  { month: "Mar", ade: 64, poly: 31, beers: 25 },
  { month: "Apr", ade: 71, poly: 39, beers: 29 },
  { month: "May", ade: 82, poly: 43, beers: 33 },
  { month: "Jun", ade: 102, poly: 51, beers: 41 }
];

