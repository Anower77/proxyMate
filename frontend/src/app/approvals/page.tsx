import { DashboardShell } from "@/components/dashboard-shell";
import { PhasePlaceholder } from "@/components/phase-placeholder";

export default function ApprovalsPage() {
  return (
    <DashboardShell
      title="Approval Requests"
      subtitle="Human-in-the-loop approval queue bound to exact requested commitments"
    >
      <PhasePlaceholder
        phase="Phase 7"
        moduleName="Approval Management"
        description="Displays pending and historical approval requests with risk classification, expiration countdown, and cryptographic payload binding."
        plannedCapabilities={[
          "Approve or reject exact proposed agent responses",
          "Risk classification & expiration enforcement",
          "Real-time WebSocket alert notifications",
          "Full decision audit history",
        ]}
      />
    </DashboardShell>
  );
}
