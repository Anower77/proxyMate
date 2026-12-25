import { DashboardShell } from "@/components/dashboard-shell";
import { PhasePlaceholder } from "@/components/phase-placeholder";

export default function DocumentsPage() {
  return (
    <DashboardShell
      title="Documents"
      subtitle="Upload PDF, DOCX, TXT, Markdown, and manual knowledge notes"
    >
      <PhasePlaceholder
        phase="Phase 3"
        moduleName="Document Processing Pipeline"
        description="Ingests documents through Extraction → Normalization → Chunking → Metadata Extraction → Embedding Generation → pgvector storage."
        plannedCapabilities={[
          "Secure upload for PDF, DOCX, TXT, Markdown",
          "Manual knowledge authoring & versioning",
          "Chunk inspection & checksum deduplication",
          "Owner approval before active RAG injection",
        ]}
      />
    </DashboardShell>
  );
}
