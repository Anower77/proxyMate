import { DashboardShell } from "@/components/dashboard-shell";
import { PhasePlaceholder } from "@/components/phase-placeholder";

export default function MeetingsPage() {
  return (
    <DashboardShell
      title="Meetings"
      subtitle="Schedule, dispatch, and review Google Meet sessions"
    >
      <PhasePlaceholder
        phase="Phase 4"
        moduleName="Meeting Management & Google Meet Connector"
        description="Manages Google Meet sessions through the provider-independent MeetingProvider interface (Recall.ai initial adapter)."
        plannedCapabilities={[
          "Create & schedule Google Meet bot sessions",
          "Track joining, waiting room, in-call, and completion states",
          "Monitor participant join/leave events",
          "Per-meeting media and AI cost attribution",
        ]}
      />
    </DashboardShell>
  );
}
