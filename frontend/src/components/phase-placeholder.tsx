import { Clock } from "lucide-react";

export function PhasePlaceholder({
  phase,
  moduleName,
  description,
  plannedCapabilities,
}: {
  phase: string;
  moduleName: string;
  description: string;
  plannedCapabilities: string[];
}) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-6">
      <div className="inline-flex items-center gap-2 px-2.5 py-1 rounded-full bg-amber-500/10 border border-amber-500/30 text-amber-300 text-xs font-medium mb-4">
        <Clock className="w-3.5 h-3.5" />
        Scheduled for {phase}
      </div>
      <h2 className="text-lg font-semibold text-white">{moduleName}</h2>
      <p className="text-sm text-slate-300 mt-2 max-w-2xl">{description}</p>
      <div className="mt-5">
        <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">
          Planned Capabilities
        </h3>
        <ul className="grid grid-cols-1 sm:grid-cols-2 gap-2">
          {plannedCapabilities.map((item) => (
            <li
              key={item}
              className="text-xs text-slate-300 bg-slate-950/70 border border-slate-800 rounded-lg px-3 py-2"
            >
              {item}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
