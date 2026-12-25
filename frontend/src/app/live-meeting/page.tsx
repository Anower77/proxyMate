import { DashboardShell } from "@/components/dashboard-shell";
import { MicOff, Pause, Play, PhoneCall, PhoneOff, Square } from "lucide-react";

const CONTROLS = [
  { label: "Join", icon: PhoneCall },
  { label: "Leave", icon: PhoneOff },
  { label: "Pause", icon: Pause },
  { label: "Resume", icon: Play },
  { label: "Mute Output", icon: MicOff },
  { label: "Stop Speaking", icon: Square },
];

export default function LiveMeetingPage() {
  return (
    <DashboardShell
      title="Live Meeting"
      subtitle="Real-time Google Meet control plane, transcript stream, and inline approval gates"
    >
      <div className="mb-6 rounded-xl border border-amber-500/30 bg-amber-500/10 p-4 text-xs text-amber-200">
        Live WebSocket meeting streaming and Google Meet bot controls require
        Phase 4–8 (<code>MeetingProvider</code> + Recall.ai adapter + OpenAI
        Realtime). Controls below reflect the target operator console layout.
      </div>

      <div className="flex flex-wrap gap-2 mb-6">
        {CONTROLS.map((ctrl) => {
          const Icon = ctrl.icon;
          return (
            <button
              key={ctrl.label}
              type="button"
              disabled
              className="inline-flex items-center gap-2 rounded-lg border border-slate-800 bg-slate-900 px-3 py-2 text-xs font-medium text-slate-400 opacity-60 cursor-not-allowed"
            >
              <Icon className="w-3.5 h-3.5" />
              {ctrl.label}
            </button>
          );
        })}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 rounded-xl border border-slate-800 bg-slate-900/70 p-5">
          <div className="flex items-center justify-between mb-3">
            <h2 className="text-sm font-semibold text-white">Live Transcript</h2>
            <span className="text-xs text-slate-400">No active meeting</span>
          </div>
          <div className="h-64 rounded-lg border border-slate-800 bg-slate-950 p-4 text-xs text-slate-500 flex items-center justify-center">
            Live speaker-attributed transcript segments will stream here over
            authenticated WebSockets.
          </div>
        </div>

        <div className="space-y-4">
          <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-5">
            <h2 className="text-sm font-semibold text-white mb-2">
              Participants &amp; Audio Activity
            </h2>
            <p className="text-xs text-slate-500">
              Awaiting active Google Meet session.
            </p>
          </div>
          <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-5">
            <h2 className="text-sm font-semibold text-white mb-2">
              Pending Approval Requests
            </h2>
            <p className="text-xs text-slate-500">
              High-risk commitment requests will appear here with Approve /
              Reject controls.
            </p>
          </div>
        </div>
      </div>
    </DashboardShell>
  );
}
