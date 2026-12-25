import { DashboardShell } from "@/components/dashboard-shell";
import { PhasePlaceholder } from "@/components/phase-placeholder";

export default function MemoryPage() {
  return (
    <DashboardShell
      title="Memory"
      subtitle="Semantic, Episodic, and Procedural long-term memory with owner review"
    >
      <PhasePlaceholder
        phase="Phase 10"
        moduleName="Three-Tier Memory & Evaluation"
        description="Curates Semantic facts, Episodic meeting experiences, and Procedural behavioral rules via Extraction → Validation → Conflict Detection → Owner Review."
        plannedCapabilities={[
          "Semantic, Episodic, and Procedural memory browsers",
          "Conflict detection against established personal facts",
          "Immutable memory version history",
          "Owner feedback & evaluation dataset tracking",
        ]}
      />
    </DashboardShell>
  );
}
