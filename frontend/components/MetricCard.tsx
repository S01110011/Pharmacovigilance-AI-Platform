type Props = {
  label: string;
  value: string;
  delta: string;
  tone: string;
};

export function MetricCard({ label, value, delta, tone }: Props) {
  return (
    <section className="rounded-md border border-slate-200 bg-white p-4 shadow-sm">
      <div className="text-sm font-medium text-slate-600">{label}</div>
      <div className="mt-3 flex items-end justify-between">
        <span className="text-3xl font-semibold tracking-normal text-ink">{value}</span>
        <span className={`text-sm font-semibold ${tone}`}>{delta}</span>
      </div>
    </section>
  );
}

