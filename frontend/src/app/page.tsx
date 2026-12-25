"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { CheckCircle2, AlertTriangle, Bot, Database, Server } from "lucide-react";
import { DashboardShell } from "@/components/dashboard-shell";
import { api } from "@/lib/api";
import type { AgentProfile, HealthResponse, IntegrationStatus } from "@/types/api";

export default function OverviewPage() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [profile, setProfile] = useState<AgentProfile | null>(null);
  const [integrations, setIntegrations] = useState<IntegrationStatus[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let active = true;
    Promise.all([api.health(), api.getAgentProfile(), api.getIntegrations()])
      .then(([h, p, ints]) => {
        if (!active) return;
        setHealth(h);
        setProfile(p);
        setIntegrations(ints);
      })
      .catch((err) => {
        if (!active) return;
        setError(err instanceof Error ? err.message : "Failed to load overview");
      });
    return () => {
      active = false;
    };
  }, []);

  return (
    <DashboardShell
      title="Overview"
      subtitle="System readiness, active ProxyMate identity, and modular monolith phase status"
    >
      {error && (
        <div className="mb-6 rounded-xl border border-rose-500/40 bg-rose-500/10 p-4 text-sm text-rose-300">
          {error}
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-5">
          <div className="flex items-center justify-between text-slate-400 text-xs mb-2">
            <span>Backend API &amp; Auth</span>
            <Server className="w-4 h-4 text-indigo-400" />
          </div>
          <div className="text-xl font-semibold text-white">
            {health ? health.status.toUpperCase() : "Checking..."}
          </div>
          <p className="text-xs text-slate-400 mt-1">
            FastAPI modular monolith (/api/v1)
          </p>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-5">
          <div className="flex items-center justify-between text-slate-400 text-xs mb-2">
            <span>PostgreSQL + pgvector</span>
            <Database className="w-4 h-4 text-emerald-400" />
          </div>
          <div className="text-xl font-semibold text-white">
            {health?.dependencies.postgres ?? "..."}
          </div>
          <p className="text-xs text-slate-400 mt-1">
            Relational core + vector readiness
          </p>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-5">
          <div className="flex items-center justify-between text-slate-400 text-xs mb-2">
            <span>Redis &amp; Celery Broker</span>
            <Database className="w-4 h-4 text-amber-400" />
          </div>
          <div className="text-xl font-semibold text-white">
            {health?.dependencies.redis ?? "..."}
          </div>
          <p className="text-xs text-slate-400 mt-1">
            Real-time state &amp; async task queue
          </p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-6">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-2">
              <Bot className="w-5 h-5 text-indigo-400" />
              <h2 className="text-base font-semibold text-white">
                Active Representative Identity
              </h2>
            </div>
            <Link
              href="/agent-config"
              className="text-xs text-indigo-400 hover:text-indigo-300"
            >
              Configure →
            </Link>
          </div>
          {profile ? (
            <div className="space-y-3 text-sm">
              <div>
                <span className="text-xs text-slate-400 block">Agent Name</span>
                <span className="text-white font-medium">
                  {profile.agent_name}
                </span>
              </div>
              <div>
                <span className="text-xs text-slate-400 block">
                  Represented Principal
                </span>
                <span className="text-white font-medium">
                  {profile.represented_person_name}
                </span>
              </div>
              <div>
                <span className="text-xs text-slate-400 block">
                  Mandatory Disclosure Statement
                </span>
                <p className="text-xs text-slate-300 bg-slate-950 border border-slate-800 rounded-lg p-3 mt-1">
                  {profile.disclosure_statement}
                </p>
              </div>
            </div>
          ) : (
            <div className="text-xs text-slate-400">Loading profile...</div>
          )}
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-6">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-base font-semibold text-white">
              External Provider Readiness
            </h2>
            <Link
              href="/settings"
              className="text-xs text-indigo-400 hover:text-indigo-300"
            >
              Settings &amp; Audit →
            </Link>
          </div>
          <div className="space-y-3">
            {integrations.map((item) => (
              <div
                key={item.provider}
                className="rounded-lg border border-slate-800 bg-slate-950/70 p-3 flex items-start gap-3"
              >
                {item.configured ? (
                  <CheckCircle2 className="w-4 h-4 text-emerald-400 mt-0.5 shrink-0" />
                ) : (
                  <AlertTriangle className="w-4 h-4 text-amber-400 mt-0.5 shrink-0" />
                )}
                <div>
                  <div className="flex items-center gap-2">
                    <span className="text-sm font-medium text-white">
                      {item.provider}
                    </span>
                    <span className="text-[11px] px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                      {item.configured ? "Configured" : "Credentials Missing"}
                    </span>
                  </div>
                  <p className="text-xs text-slate-400 mt-1">{item.notes}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </DashboardShell>
  );
}
