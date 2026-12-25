import { DashboardShell } from "@/components/dashboard-shell";
import { PhasePlaceholder } from "@/components/phase-placeholder";

export default function ReportsPage() {
  return (
    <DashboardShell
      title="Meeting Reports"
      subtitle="17-section structured post-meeting intelligence with transcript evidence"
    >
      <PhasePlaceholder
        phase="Phase 9"
        moduleName="Post-Meeting Report Generation"
        description="Celery-backed asynchronous pipeline generating structured meeting reports distinguishing agreed decisions, suggestions, rejected proposals, and action items."
        plannedCapabilities={[
          "17 structured report sections with evidence timestamps",
          "Explicit decisions vs. suggestions vs. pending items",
          "Assigned responsibilities, deadlines, and commitments",
          "Knowledge gaps & proposed memory updates",
        ]}
      />
    </DashboardShell>
  );
}
