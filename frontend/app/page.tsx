import { Activity, Bell, BrainCircuit, ShieldCheck } from "lucide-react";
import { MetricCard } from "@/components/MetricCard";
import { metrics, signals, trend } from "@/lib/sample";

export default function Dashboard() {
  const maxTrend = Math.max(...trend.flatMap((item) => [item.ade, item.poly, item.beers]));

  return (
    <main className="min-h-screen">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
          <div>
            <h1 className="text-xl font-semibold tracking-normal text-ink">Pharmacovigilance AI Platform</h1>
            <p className="mt-1 text-sm text-slate-600">Medication safety intelligence for geriatric and regulated care.</p>
          </div>
          <div className="flex items-center gap-2 rounded-md border border-teal-200 bg-teal-50 px-3 py-2 text-sm font-medium text-teal-800">
            <ShieldCheck size={18} aria-hidden />
            Validated rules mode
          </div>
        </div>
      </header>

      <div className="mx-auto grid max-w-7xl gap-6 px-6 py-6">
        <section className="grid gap-4 md:grid-cols-4">
          {metrics.map((metric) => (
            <MetricCard key={metric.label} {...metric} />
          ))}
        </section>

        <section className="grid gap-6 lg:grid-cols-[1.4fr_1fr]">
          <div className="rounded-md border border-slate-200 bg-white p-5 shadow-sm">
            <div className="mb-4 flex items-center justify-between">
              <h2 className="text-base font-semibold text-ink">Epidemiologic signal trend</h2>
              <Activity size={20} className="text-teal-700" aria-hidden />
            </div>
            <div className="grid h-72 grid-cols-6 items-end gap-3 border-b border-l border-slate-200 px-3 pb-3">
              {trend.map((item) => (
                <div key={item.month} className="flex h-full flex-col justify-end gap-1">
                  <div className="rounded-t-sm bg-red-700" style={{ height: `${(item.ade / maxTrend) * 100}%` }} />
                  <div className="rounded-t-sm bg-amber-600" style={{ height: `${(item.poly / maxTrend) * 100}%` }} />
                  <div className="rounded-t-sm bg-teal-700" style={{ height: `${(item.beers / maxTrend) * 100}%` }} />
                  <span className="pt-2 text-center text-xs font-medium text-slate-600">{item.month}</span>
                </div>
              ))}
            </div>
            <div className="mt-4 flex gap-4 text-sm text-slate-600">
              <span className="flex items-center gap-2"><i className="h-3 w-3 bg-red-700" /> ADE</span>
              <span className="flex items-center gap-2"><i className="h-3 w-3 bg-amber-600" /> Polypharmacy</span>
              <span className="flex items-center gap-2"><i className="h-3 w-3 bg-teal-700" /> Beers</span>
            </div>
          </div>

          <div className="rounded-md border border-slate-200 bg-white p-5 shadow-sm">
            <div className="mb-4 flex items-center justify-between">
              <h2 className="text-base font-semibold text-ink">Clinical AI safety</h2>
              <BrainCircuit size={20} className="text-teal-700" aria-hidden />
            </div>
            <div className="space-y-4">
              {["Accuracy", "Clinical safety", "Completeness", "Evidence support"].map((label, index) => {
                const value = [94, 97, 88, 86][index];
                return (
                  <div key={label}>
                    <div className="mb-1 flex justify-between text-sm">
                      <span className="font-medium text-slate-700">{label}</span>
                      <span className="text-slate-600">{value}%</span>
                    </div>
                    <div className="h-2 rounded-sm bg-slate-100">
                      <div className="h-2 rounded-sm bg-teal-700" style={{ width: `${value}%` }} />
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </section>

        <section className="rounded-md border border-slate-200 bg-white shadow-sm">
          <div className="flex items-center justify-between border-b border-slate-200 p-5">
            <h2 className="text-base font-semibold text-ink">Priority medication safety worklist</h2>
            <Bell size={20} className="text-amber-700" aria-hidden />
          </div>
          <div className="overflow-x-auto">
            <table className="w-full min-w-[760px] text-left text-sm">
              <thead className="bg-slate-50 text-slate-600">
                <tr>
                  <th className="px-5 py-3 font-semibold">Signal</th>
                  <th className="px-5 py-3 font-semibold">Severity</th>
                  <th className="px-5 py-3 font-semibold">Cases</th>
                  <th className="px-5 py-3 font-semibold">Recommended action</th>
                </tr>
              </thead>
              <tbody>
                {signals.map((signal) => (
                  <tr key={signal.drug} className="border-t border-slate-100">
                    <td className="px-5 py-4 font-medium text-ink">{signal.drug}</td>
                    <td className="px-5 py-4 text-slate-700">{signal.severity}</td>
                    <td className="px-5 py-4 text-slate-700">{signal.cases}</td>
                    <td className="px-5 py-4 text-slate-700">{signal.action}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      </div>
    </main>
  );
}

