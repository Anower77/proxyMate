"use client";

import { useEffect, useState, type FormEvent } from "react";
import { DashboardShell } from "@/components/dashboard-shell";
import { api, ApiClientError } from "@/lib/api";
import type { AgentPreference, AgentProfile } from "@/types/api";

export default function AgentConfigPage() {
  const [profile, setProfile] = useState<AgentProfile | null>(null);
  const [prefs, setPrefs] = useState<AgentPreference | null>(null);
  const [skillsInput, setSkillsInput] = useState("");
  const [statusMessage, setStatusMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    Promise.all([api.getAgentProfile(), api.getAgentPreferences()])
      .then(([p, pr]) => {
        setProfile(p);
        setPrefs(pr);
        setSkillsInput(p.technical_skills.join(", "));
      })
      .catch((err) => {
        setError(err instanceof Error ? err.message : "Failed to load config");
      });
  }, []);

  const handleSaveProfile = async (e: FormEvent) => {
    e.preventDefault();
    if (!profile) return;
    setSaving(true);
    setStatusMessage(null);
    setError(null);
    try {
      const updated = await api.updateAgentProfile({
        agent_name: profile.agent_name,
        represented_person_name: profile.represented_person_name,
        headline: profile.headline,
        professional_background: profile.professional_background,
        work_experience: profile.work_experience,
        technical_skills: skillsInput
          .split(",")
          .map((s) => s.trim())
          .filter(Boolean),
        projects_summary: profile.projects_summary,
        architecture_knowledge: profile.architecture_knowledge,
        communication_style: profile.communication_style,
        professional_opinions: profile.professional_opinions,
        disclosure_statement: profile.disclosure_statement,
      });
      setProfile(updated);
      setStatusMessage("Agent identity profile saved and audited.");
    } catch (err) {
      setError(
        err instanceof ApiClientError ? err.message : "Failed to save profile"
      );
    } finally {
      setSaving(false);
    }
  };

  const handleSavePrefs = async (e: FormEvent) => {
    e.preventDefault();
    if (!prefs) return;
    setSaving(true);
    setStatusMessage(null);
    setError(null);
    try {
      const updated = await api.updateAgentPreferences({
        tone: prefs.tone,
        conciseness_level: prefs.conciseness_level,
        min_confidence_threshold: prefs.min_confidence_threshold,
        silence_wait_ms: prefs.silence_wait_ms,
        auto_disclose_identity: prefs.auto_disclose_identity,
        require_approval_for_commitments:
          prefs.require_approval_for_commitments,
        custom_directives: prefs.custom_directives,
      });
      setPrefs(updated);
      setStatusMessage("Behavioral preferences saved and audited.");
    } catch (err) {
      setError(
        err instanceof ApiClientError
          ? err.message
          : "Failed to save preferences"
      );
    } finally {
      setSaving(false);
    }
  };

  return (
    <DashboardShell
      title="Agent Configuration"
      subtitle="Configure ProxyMate's identity, Anower Hossain representation profile, and behavioral boundaries"
    >
      {statusMessage && (
        <div className="mb-4 rounded-lg border border-emerald-500/40 bg-emerald-500/10 px-4 py-2.5 text-xs text-emerald-300">
          {statusMessage}
        </div>
      )}
      {error && (
        <div className="mb-4 rounded-lg border border-rose-500/40 bg-rose-500/10 px-4 py-2.5 text-xs text-rose-300">
          {error}
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <form
          onSubmit={handleSaveProfile}
          className="rounded-xl border border-slate-800 bg-slate-900/70 p-6 space-y-4"
        >
          <h2 className="text-base font-semibold text-white">
            Representation Profile
          </h2>
          {profile ? (
            <>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs text-slate-400 mb-1">
                    Agent Name
                  </label>
                  <input
                    value={profile.agent_name}
                    onChange={(e) =>
                      setProfile({ ...profile, agent_name: e.target.value })
                    }
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                  />
                </div>
                <div>
                  <label className="block text-xs text-slate-400 mb-1">
                    Represented Person
                  </label>
                  <input
                    value={profile.represented_person_name}
                    onChange={(e) =>
                      setProfile({
                        ...profile,
                        represented_person_name: e.target.value,
                      })
                    }
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                  />
                </div>
              </div>

              <div>
                <label className="block text-xs text-slate-400 mb-1">
                  Professional Headline
                </label>
                <input
                  value={profile.headline}
                  onChange={(e) =>
                    setProfile({ ...profile, headline: e.target.value })
                  }
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                />
              </div>

              <div>
                <label className="block text-xs text-slate-400 mb-1">
                  Technical Skills (comma-separated)
                </label>
                <input
                  value={skillsInput}
                  onChange={(e) => setSkillsInput(e.target.value)}
                  placeholder="Python, FastAPI, PostgreSQL, AWS, Next.js"
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                />
              </div>

              <div>
                <label className="block text-xs text-slate-400 mb-1">
                  Professional Background
                </label>
                <textarea
                  rows={3}
                  value={profile.professional_background}
                  onChange={(e) =>
                    setProfile({
                      ...profile,
                      professional_background: e.target.value,
                    })
                  }
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                />
              </div>

              <div>
                <label className="block text-xs text-slate-400 mb-1">
                  Architecture Knowledge
                </label>
                <textarea
                  rows={3}
                  value={profile.architecture_knowledge}
                  onChange={(e) =>
                    setProfile({
                      ...profile,
                      architecture_knowledge: e.target.value,
                    })
                  }
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                />
              </div>

              <div>
                <label className="block text-xs text-slate-400 mb-1">
                  Mandatory AI Disclosure Statement
                </label>
                <textarea
                  rows={2}
                  value={profile.disclosure_statement}
                  onChange={(e) =>
                    setProfile({
                      ...profile,
                      disclosure_statement: e.target.value,
                    })
                  }
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                />
              </div>

              <button
                type="submit"
                disabled={saving}
                className="rounded-lg bg-indigo-600 hover:bg-indigo-500 px-4 py-2 text-sm font-medium text-white disabled:opacity-60"
              >
                Save Representation Profile
              </button>
            </>
          ) : (
            <div className="text-xs text-slate-400">Loading profile...</div>
          )}
        </form>

        <form
          onSubmit={handleSavePrefs}
          className="rounded-xl border border-slate-800 bg-slate-900/70 p-6 space-y-4 h-fit"
        >
          <h2 className="text-base font-semibold text-white">
            Behavioral &amp; Safety Preferences
          </h2>
          {prefs ? (
            <>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs text-slate-400 mb-1">
                    Tone
                  </label>
                  <input
                    value={prefs.tone}
                    onChange={(e) =>
                      setPrefs({ ...prefs, tone: e.target.value })
                    }
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                  />
                </div>
                <div>
                  <label className="block text-xs text-slate-400 mb-1">
                    Conciseness Level
                  </label>
                  <input
                    value={prefs.conciseness_level}
                    onChange={(e) =>
                      setPrefs({ ...prefs, conciseness_level: e.target.value })
                    }
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                  />
                </div>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs text-slate-400 mb-1">
                    Min Evidence Confidence (0–1)
                  </label>
                  <input
                    type="number"
                    step="0.05"
                    min={0}
                    max={1}
                    value={prefs.min_confidence_threshold}
                    onChange={(e) =>
                      setPrefs({
                        ...prefs,
                        min_confidence_threshold: Number(e.target.value),
                      })
                    }
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                  />
                </div>
                <div>
                  <label className="block text-xs text-slate-400 mb-1">
                    Silence Wait (ms)
                  </label>
                  <input
                    type="number"
                    min={200}
                    max={5000}
                    value={prefs.silence_wait_ms}
                    onChange={(e) =>
                      setPrefs({
                        ...prefs,
                        silence_wait_ms: Number(e.target.value),
                      })
                    }
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white"
                  />
                </div>
              </div>

              <label className="flex items-center gap-2 text-sm text-slate-300">
                <input
                  type="checkbox"
                  checked={prefs.auto_disclose_identity}
                  onChange={(e) =>
                    setPrefs({
                      ...prefs,
                      auto_disclose_identity: e.target.checked,
                    })
                  }
                />
                Always disclose AI representative identity on join
              </label>

              <label className="flex items-center gap-2 text-sm text-slate-300">
                <input
                  type="checkbox"
                  checked={prefs.require_approval_for_commitments}
                  onChange={(e) =>
                    setPrefs({
                      ...prefs,
                      require_approval_for_commitments: e.target.checked,
                    })
                  }
                />
                Require explicit owner approval before making commitments
              </label>

              <button
                type="submit"
                disabled={saving}
                className="rounded-lg bg-indigo-600 hover:bg-indigo-500 px-4 py-2 text-sm font-medium text-white disabled:opacity-60"
              >
                Save Behavioral Preferences
              </button>
            </>
          ) : (
            <div className="text-xs text-slate-400">Loading preferences...</div>
          )}
        </form>
      </div>
    </DashboardShell>
  );
}
