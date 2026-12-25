"use client";

import { useEffect, useState } from "react";
import { DashboardShell } from "@/components/dashboard-shell";
import { api } from "@/lib/api";
import type { AuditLogEntry, IntegrationStatus } from "@/types/api";

export default function SettingsPage() {
  const [integrations, setIntegrations] = useState<IntegrationStatus[]>([]);
  const [logs, setLogs] = useState<AuditLogEntry[]>([]);

  useEffect(() => {
    Promise.all([api.getIntegrations(), api.getAuditLogs(30, 0)])
      .then(([ints, auditLogs]) => {
        setIntegrations(ints);
        setLogs(auditLogs);
      })
      .catch(() => {});
  }, []);

  return (
    <DashboardShell
      title="Settings"
      subtitle="External provider configuration status and immutable security audit log"
    >
      <div className="space-y-6">
        <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-6">
          <h2 className="text-base font-semibold text-white mb-4">
            Configured Integrations
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {integrations.map((item) => (
              <div
                key={item.provider}
                className="rounded-lg border border-slate-800 bg-slate-950 p-4"
              >
                <div className="flex items-center justify-between">
                  <span className="text-sm font-medium text-white">
                    {item.provider}
                  </span>
                  <span
                    className={`text-xs px-2 py-0.5 rounded ${
                      item.configured
                        ? "bg-emerald-500/20 text-emerald-300"
                        : "bg-amber-500/20 text-amber-300"
                    }`}
                  >
                    {item.configured ? "Configured" : "Not Configured"}
                  </span>
                </div>
                <p className="text-xs text-slate-400 mt-2">{item.notes}</p>
              </div>
            ))}
          </div>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-6">
          <h2 className="text-base font-semibold text-white mb-4">
            Recent Audit Logs
          </h2>
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="border-b border-slate-800 text-slate-400">
                <tr>
                  <th className="py-2 pr-4">Timestamp</th>
                  <th className="py-2 pr-4">Action</th>
                  <th className="py-2 pr-4">Resource</th>
                  <th className="py-2 pr-4">IP Address</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/70 text-slate-300">
                {logs.map((log) => (
                  <tr key={log.id}>
                    <td className="py-2 pr-4 whitespace-nowrap text-slate-400">
                      {new Date(log.created_at).toLocaleString()}
                    </td>
                    <td className="py-2 pr-4 font-mono text-indigo-300">
                      {log.action}
                    </td>
                    <td className="py-2 pr-4">
                      {log.resource_type}
                      {log.resource_id ? ` (${log.resource_id.slice(0, 8)})` : ""}
                    </td>
                    <td className="py-2 pr-4 text-slate-400">
                      {log.ip_address ?? "—"}
                    </td>
                  </tr>
                ))}
                {logs.length === 0 && (
                  <tr>
                    <td colSpan={4} className="py-4 text-slate-500">
                      No audit events recorded yet.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </DashboardShell>
  );
}
