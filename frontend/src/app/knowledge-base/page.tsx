import { DashboardShell } from "@/components/dashboard-shell";
import { PhasePlaceholder } from "@/components/phase-placeholder";

export default function KnowledgeBasePage() {
  return (
    <DashboardShell
      title="Knowledge Base"
      subtitle="Organized namespaces, hybrid retrieval testing, and evidence inspection"
    >
      <PhasePlaceholder
        phase="Phase 3"
        moduleName="Knowledge Management & Hybrid RAG"
        description="Personal professional brain backed by PostgreSQL + pgvector cosine search, full-text search, and reranking across 8 namespaces."
        plannedCapabilities={[
          "Namespaces: Personal, Professional, Technical, Projects, Preferences, Meeting History, Decisions, Procedures",
          "Hybrid vector + full-text search & rerank testing",
          "Document-level access filtering & approval status",
          "Citation & evidence provenance inspection",
        ]}
      />
    </DashboardShell>
  );
}
