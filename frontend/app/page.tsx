import {
  Activity,
  AlertTriangle,
  Beaker,
  Brain,
  Database,
  FileCheck2,
  GitBranch,
  ShieldCheck
} from "lucide-react";

const modules = [
  { label: "QSAR / ADMET", value: "0.82", detail: "mean confidence", icon: Beaker },
  { label: "Virtual Screening", value: "3", detail: "ranked candidates", icon: Brain },
  { label: "FAERS Signals", value: "2.41", detail: "ROR watchlist", icon: AlertTriangle },
  { label: "Regulatory", value: "100%", detail: "control readiness", icon: ShieldCheck }
];

const candidates = [
  { id: "CMPD-ASPIRIN", admet: 0.86, hERG: "low", cyp: "CYP2C9 review", rank: 1 },
  { id: "CMPD-CAFFEINE", admet: 0.74, hERG: "moderate", cyp: "CYP3A4 watch", rank: 2 },
  { id: "CMPD-METFORMIN", admet: 0.91, hERG: "low", cyp: "none", rank: 3 }
];

const signals = [
  { drug: "aspirin", event: "gastrointestinal bleeding", ror: 3.12, triage: "review" },
  { drug: "metformin", event: "lactic acidosis", ror: 4.07, triage: "urgent" }
];

export default function Home() {
  return (
    <main className="min-h-screen bg-panel">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
          <div>
            <h1 className="text-xl font-semibold text-ink">Pharmaceutical AI Discovery Platform</h1>
            <p className="text-sm text-slate-600">Drug discovery, safety surveillance, XAI, and MLOps cockpit</p>
          </div>
          <div className="flex items-center gap-2 rounded-md border border-emerald-200 bg-emerald-50 px-3 py-2 text-sm font-medium text-emerald-800">
            <Activity size={16} aria-hidden />
            Operational
          </div>
        </div>
      </header>

      <section className="mx-auto grid max-w-7xl gap-5 px-6 py-6 md:grid-cols-4">
        {modules.map((item) => {
          const Icon = item.icon;
          return (
            <article key={item.label} className="rounded-md border border-slate-200 bg-white p-4 shadow-sm">
              <div className="flex items-center justify-between">
                <span className="text-sm font-medium text-slate-600">{item.label}</span>
                <Icon size={18} className="text-teal" aria-hidden />
              </div>
              <div className="mt-4 text-3xl font-semibold text-ink">{item.value}</div>
              <div className="mt-1 text-sm text-slate-500">{item.detail}</div>
            </article>
          );
        })}
      </section>

      <section className="mx-auto grid max-w-7xl gap-6 px-6 pb-8 lg:grid-cols-[1.4fr_1fr]">
        <div className="rounded-md border border-slate-200 bg-white shadow-sm">
          <div className="flex items-center justify-between border-b border-slate-200 px-5 py-4">
            <div>
              <h2 className="text-base font-semibold">Molecular Screening Queue</h2>
              <p className="text-sm text-slate-500">Similarity, ADMET, hERG, and CYP450 prioritization</p>
            </div>
            <Database size={20} className="text-teal" aria-hidden />
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead className="bg-slate-50 text-slate-600">
                <tr>
                  <th className="px-5 py-3 font-medium">Rank</th>
                  <th className="px-5 py-3 font-medium">Compound</th>
                  <th className="px-5 py-3 font-medium">ADMET</th>
                  <th className="px-5 py-3 font-medium">hERG</th>
                  <th className="px-5 py-3 font-medium">CYP450</th>
                </tr>
              </thead>
              <tbody>
                {candidates.map((candidate) => (
                  <tr key={candidate.id} className="border-t border-slate-100">
                    <td className="px-5 py-4 font-semibold">{candidate.rank}</td>
                    <td className="px-5 py-4">{candidate.id}</td>
                    <td className="px-5 py-4">{candidate.admet.toFixed(2)}</td>
                    <td className="px-5 py-4">{candidate.hERG}</td>
                    <td className="px-5 py-4">{candidate.cyp}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <aside className="space-y-6">
          <div className="rounded-md border border-slate-200 bg-white p-5 shadow-sm">
            <div className="flex items-center justify-between">
              <h2 className="text-base font-semibold">Pharmacovigilance Signals</h2>
              <AlertTriangle size={20} className="text-amber" aria-hidden />
            </div>
            <div className="mt-4 space-y-3">
              {signals.map((signal) => (
                <div key={`${signal.drug}-${signal.event}`} className="rounded-md border border-slate-200 p-3">
                  <div className="flex items-center justify-between gap-3">
                    <span className="font-medium">{signal.drug}</span>
                    <span className="rounded bg-rose-50 px-2 py-1 text-xs font-semibold text-coral">{signal.triage}</span>
                  </div>
                  <p className="mt-1 text-sm text-slate-600">{signal.event}</p>
                  <p className="mt-2 text-sm font-medium">ROR {signal.ror.toFixed(2)}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="rounded-md border border-slate-200 bg-white p-5 shadow-sm">
            <div className="flex items-center justify-between">
              <h2 className="text-base font-semibold">MLOps Governance</h2>
              <GitBranch size={20} className="text-teal" aria-hidden />
            </div>
            <div className="mt-4 grid grid-cols-2 gap-3 text-sm">
              <Status label="MLflow" value="tracking" />
              <Status label="DVC" value="versioned" />
              <Status label="Airflow" value="scheduled" />
              <Status label="CI/CD" value="guarded" />
            </div>
          </div>

          <div className="rounded-md border border-slate-200 bg-white p-5 shadow-sm">
            <div className="flex items-center justify-between">
              <h2 className="text-base font-semibold">Regulatory Evidence</h2>
              <FileCheck2 size={20} className="text-teal" aria-hidden />
            </div>
            <p className="mt-3 text-sm leading-6 text-slate-600">
              LGPD, GDPR, RBAC, audit logging, security headers, encryption-ready deployment, and model validation reports are represented in the baseline.
            </p>
          </div>
        </aside>
      </section>
    </main>
  );
}

function Status({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-md border border-slate-200 bg-slate-50 p-3">
      <div className="font-medium text-ink">{label}</div>
      <div className="mt-1 text-slate-500">{value}</div>
    </div>
  );
}

