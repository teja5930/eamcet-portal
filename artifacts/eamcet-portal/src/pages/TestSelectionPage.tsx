import { useState, useEffect } from "react";
import { useLocation } from "wouter";
import { useAuth } from "@/contexts/AuthContext";
import AppLayout from "@/components/AppLayout";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Zap, Settings2, Lock, CreditCard, Check } from "lucide-react";

import { API_BASE } from "@/lib/utils";

const ALLOWED_MODES: Record<string, string[]> = {
  free: ["mock"],
  practice: ["mock", "custom"],
  pro: ["mock", "custom"],
};

const DIFFICULTIES = ["Easy", "Medium", "Hard"];

export default function TestSelectionPage() {
  const { user, getAuthHeaders, refreshSession } = useAuth();
  const [, setLocation] = useLocation();
  const [credits, setCredits] = useState<any>(null);
  const [subjects, setSubjects] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  const [customSubjects, setCustomSubjects] = useState<string[]>([]);
  const [customTopics, setCustomTopics] = useState<string[]>([]);
  const [customDifficulties, setCustomDifficulties] = useState<string[]>([]);
  const [customCount, setCustomCount] = useState(10);

  useEffect(() => {
    async function load() {
      try {
        let headers = getAuthHeaders();
        const [credRes, subjRes] = await Promise.all([
          fetch(`${API_BASE}/credits`, { headers }),
          fetch(`${API_BASE}/questions/subjects`),
        ]);
        if (credRes.status === 401) {
          const fresh = await refreshSession();
          if (fresh) {
            headers = { Authorization: `Bearer ${fresh.access_token}` };
            const retry = await fetch(`${API_BASE}/credits`, { headers });
            if (retry.ok) setCredits(await retry.json());
          }
        } else if (credRes.ok) {
          setCredits(await credRes.json());
        } else {
          const initRes = await fetch(`${API_BASE}/credits/init`, {
            method: "POST",
            headers: { "Content-Type": "application/json", ...headers },
          });
          if (initRes.ok) setCredits(await initRes.json());
        }
        if (subjRes.ok) setSubjects(await subjRes.json());
      } catch {}
      setLoading(false);
    }
    load();
  }, []);

  const planType: string = credits?.plan_type ?? "free";
  const allowedModes = ALLOWED_MODES[planType] ?? ALLOWED_MODES.free;
  const testsRemaining = credits?.tests_remaining ?? credits?.tests_total ?? 0;

  const availableTopics = subjects
    .filter(s => customSubjects.length === 0 || customSubjects.includes(s.name))
    .flatMap(s => s.topics || []);

  const maxQuestions = Math.min(75, (customSubjects.length || 3) * 25);

  function isModeAllowed(mode: string) {
    return allowedModes.includes(mode);
  }

  function toggleInArray(arr: string[], item: string): string[] {
    return arr.includes(item) ? arr.filter(x => x !== item) : [...arr, item];
  }

  async function startTest(mode: string) {
    if (!isModeAllowed(mode)) return;
    if (testsRemaining <= 0) {
      alert("You have used all your tests. Please upgrade your plan.");
      return;
    }
    const params = new URLSearchParams({ mode });
    setLocation(`/mock-test?${params.toString()}`);
  }

  function startCustomTest() {
    if (testsRemaining <= 0) {
      alert("You have used all your tests. Please upgrade your plan.");
      return;
    }
    const params = new URLSearchParams({ mode: "custom" });
    if (customSubjects.length > 0) params.set("subjects", customSubjects.join(","));
    if (customTopics.length > 0) params.set("topics", customTopics.join(","));
    if (customDifficulties.length > 0) params.set("difficulties", customDifficulties.join(","));
    params.set("count", String(customCount));
    setLocation(`/mock-test?${params.toString()}`);
  }

  if (loading) {
    return (
      <AppLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary" />
        </div>
      </AppLayout>
    );
  }

  return (
    <AppLayout>
      <div className="max-w-5xl mx-auto p-4 sm:p-6 md:p-10 space-y-6 sm:space-y-8">
        <div className="space-y-2">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h1 className="text-2xl sm:text-3xl font-bold tracking-tight">Choose Test Mode</h1>
            <div className="flex items-center gap-2">
              <Badge variant="outline" className="text-xs capitalize">{planType} plan</Badge>
              <Badge variant={testsRemaining > 5 ? "default" : "destructive"} className="text-sm px-3 py-1">
                {testsRemaining} tests left
              </Badge>
            </div>
          </div>
          <p className="text-muted-foreground text-sm">Select a test type to start practicing</p>
        </div>

        {planType === "free" && (
          <Card className="border-blue-500/30 bg-blue-50/50 dark:bg-blue-950/20">
            <CardContent className="py-4 flex flex-col sm:flex-row items-start sm:items-center gap-3 sm:gap-4">
              <div className="w-10 h-10 sm:w-12 sm:h-12 rounded-full bg-blue-100 dark:bg-blue-900/40 flex items-center justify-center shrink-0">
                <Zap className="h-5 w-5 sm:h-6 sm:w-6 text-blue-600 dark:text-blue-400" />
              </div>
              <div className="flex-1">
                <p className="text-sm font-semibold text-blue-900 dark:text-blue-200">
                  {testsRemaining} Free Mock {testsRemaining === 1 ? "Test" : "Tests"} Available
                </p>
                <p className="text-xs text-blue-700/70 dark:text-blue-300/70 mt-0.5">
                  Every new account gets 2 free mock tests — no payment needed.
                </p>
              </div>
              {testsRemaining <= 0 && (
                <Button size="sm" variant="outline" className="shrink-0 border-blue-300 text-blue-700 w-full sm:w-auto" onClick={() => setLocation("/pricing")}>
                  Get More
                </Button>
              )}
            </CardContent>
          </Card>
        )}

        <div className="flex items-center gap-2 text-sm text-muted-foreground bg-muted/50 rounded-lg px-4 py-2.5">
          <CreditCard className="h-4 w-4 shrink-0" />
          <span>Each test uses <strong>1 test credit</strong></span>
        </div>

        <div className="grid md:grid-cols-2 gap-6">
          <Card className="border-primary/30 shadow-sm hover:shadow-md transition-shadow">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Zap className="h-5 w-5 text-primary" /> Mock Test
              </CardTitle>
              <CardDescription>Full exam simulation with all subjects mixed together</CardDescription>
            </CardHeader>
            <CardContent>
              <ul className="text-sm text-muted-foreground space-y-1 mb-4">
                <li>5 questions per subject (15 total)</li>
                <li>Timer per question</li>
                <li>Randomized from the question bank</li>
              </ul>
              <Button className="w-full" onClick={() => startTest("mock")} disabled={testsRemaining <= 0}>
                {testsRemaining <= 0 ? <><Lock className="h-4 w-4 mr-2" /> No Credits Left</> : "Start Mock Test"}
              </Button>
            </CardContent>
          </Card>

          <Card className={`shadow-sm transition-shadow ${isModeAllowed("custom") ? "border-purple-500/30 hover:shadow-md" : "opacity-70 border-dashed"}`}>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Settings2 className="h-5 w-5 text-purple-500" /> Custom Test
                {!isModeAllowed("custom") && <Badge variant="secondary" className="ml-auto text-xs"><Lock className="h-3 w-3 mr-1" /> Practice+</Badge>}
              </CardTitle>
              <CardDescription>Build your own test — pick subjects, topics, difficulty & count</CardDescription>
            </CardHeader>
            <CardContent>
              {isModeAllowed("custom") ? (
                <div className="space-y-5">
                  <div>
                    <label className="text-sm font-medium mb-2 block">Subjects</label>
                    <p className="text-xs text-muted-foreground mb-2">Select one or more (leave empty for all)</p>
                    <div className="flex flex-wrap gap-2">
                      {subjects.map(s => (
                        <button
                          key={s.name}
                          onClick={() => {
                            setCustomSubjects(toggleInArray(customSubjects, s.name));
                            setCustomTopics([]);
                          }}
                          className={`px-3 py-1.5 rounded-full text-xs font-medium border transition-colors ${
                            customSubjects.includes(s.name)
                              ? "bg-primary text-primary-foreground border-primary"
                              : "bg-background text-muted-foreground border-border hover:border-primary/50"
                          }`}
                        >
                          {customSubjects.includes(s.name) && <Check className="h-3 w-3 inline mr-1" />}
                          {s.name}
                        </button>
                      ))}
                    </div>
                  </div>

                  <div>
                    <label className="text-sm font-medium mb-2 block">Topics</label>
                    <p className="text-xs text-muted-foreground mb-2">Select specific topics (leave empty for all)</p>
                    {availableTopics.length > 0 ? (
                      <div className="flex flex-wrap gap-1.5 max-h-32 overflow-y-auto pr-1">
                        {availableTopics.map((t: string) => (
                          <button
                            key={t}
                            onClick={() => setCustomTopics(toggleInArray(customTopics, t))}
                            className={`px-2.5 py-1 rounded-full text-xs border transition-colors ${
                              customTopics.includes(t)
                                ? "bg-purple-600 text-white border-purple-600"
                                : "bg-background text-muted-foreground border-border hover:border-purple-400"
                            }`}
                          >
                            {customTopics.includes(t) && <Check className="h-3 w-3 inline mr-1" />}
                            {t}
                          </button>
                        ))}
                      </div>
                    ) : (
                      <p className="text-xs text-muted-foreground italic">Select a subject first to see topics</p>
                    )}
                  </div>

                  <div>
                    <label className="text-sm font-medium mb-2 block">Difficulty</label>
                    <p className="text-xs text-muted-foreground mb-2">Select difficulty levels (leave empty for all)</p>
                    <div className="flex gap-2">
                      {DIFFICULTIES.map(d => (
                        <button
                          key={d}
                          onClick={() => setCustomDifficulties(toggleInArray(customDifficulties, d))}
                          className={`px-3 py-1.5 rounded-full text-xs font-medium border transition-colors ${
                            customDifficulties.includes(d)
                              ? d === "Easy" ? "bg-green-600 text-white border-green-600"
                                : d === "Medium" ? "bg-amber-500 text-white border-amber-500"
                                : "bg-red-600 text-white border-red-600"
                              : "bg-background text-muted-foreground border-border hover:border-primary/50"
                          }`}
                        >
                          {customDifficulties.includes(d) && <Check className="h-3 w-3 inline mr-1" />}
                          {d}
                        </button>
                      ))}
                    </div>
                  </div>

                  <div>
                    <label className="text-sm font-medium mb-2 block">
                      Number of Questions: <span className="text-primary">{customCount}</span>
                    </label>
                    <p className="text-xs text-muted-foreground mb-2">Max 25 per subject ({maxQuestions} total max)</p>
                    <input
                      type="range"
                      min={1}
                      max={maxQuestions}
                      value={customCount}
                      onChange={e => setCustomCount(Number(e.target.value))}
                      className="w-full accent-primary"
                    />
                    <div className="flex justify-between text-xs text-muted-foreground mt-1">
                      <span>1</span>
                      <span>{maxQuestions}</span>
                    </div>
                  </div>

                  {(customSubjects.length > 0 || customTopics.length > 0 || customDifficulties.length > 0) && (
                    <div className="text-xs text-muted-foreground bg-muted/50 rounded-md px-3 py-2">
                      <strong>Selected:</strong>{" "}
                      {customSubjects.length > 0 && <span>{customSubjects.join(", ")}</span>}
                      {customTopics.length > 0 && <span> | {customTopics.length} topic(s)</span>}
                      {customDifficulties.length > 0 && <span> | {customDifficulties.join(", ")}</span>}
                      {" "} | {customCount} questions
                    </div>
                  )}

                  <Button
                    className="w-full"
                    variant="outline"
                    onClick={startCustomTest}
                    disabled={testsRemaining <= 0 || customSubjects.length === 0}
                  >
                    {testsRemaining <= 0 ? <><Lock className="h-4 w-4 mr-2" /> No Credits Left</> : customSubjects.length === 0 ? "Select at least one subject" : "Start Custom Test"}
                  </Button>
                </div>
              ) : (
                <div className="text-center py-4">
                  <p className="text-sm text-muted-foreground mb-2">Pick your own subjects, topics, difficulty and question count</p>
                  <p className="text-sm text-muted-foreground mb-4">Available from the Practice plan onwards</p>
                  <Button variant="outline" className="w-full" onClick={() => setLocation("/pricing")}>
                    <Lock className="h-4 w-4 mr-2" /> Upgrade to Unlock
                  </Button>
                </div>
              )}
            </CardContent>
          </Card>
        </div>
      </div>
    </AppLayout>
  );
}
