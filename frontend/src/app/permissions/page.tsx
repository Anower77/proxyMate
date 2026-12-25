import { DashboardShell } from "@/components/dashboard-shell";
import { PhasePlaceholder } from "@/components/phase-placeholder";

export default function PermissionsPage() {
  return (
    <DashboardShell
      title="Permissions"
      subtitle="Deterministic Allowed, Approval-Required, and Prohibited policy rules"
    >
      <PhasePlaceholder
        phase="Phase 7"
        moduleName="Response Authorization Policy Engine"
        description="Independent deterministic policy layer ensuring ProxyMate never relies solely on LLM prompts for authorization."
        plannedCapabilities={[
          "Allowed: documented experience, projects, architecture",
          "Approval Required: deadlines, ownership, compensation, non-public info",
          "Prohibited: credentials, private PII, impersonation, legal commitments",
          "Priority-ordered rule conditions & audit trail",
        ]}
      />
    </DashboardShell>
  );
}
