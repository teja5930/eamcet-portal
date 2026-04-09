import { useEffect, useState } from "react";
import { Link } from "wouter";
import { useAuth } from "@/contexts/AuthContext";
import AppLayout from "@/components/AppLayout";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Progress } from "@/components/ui/progress";
import { Button } from "@/components/ui/button";
import { TrendingUp, TrendingDown, Clock, Target, BarChart3, BookOpen, HelpCircle, Lock, Crown } from "lucide-react";

import { API_BASE } from "@/lib/utils";

export default function AnalyticsPage() {
  const { user, getAuthHeaders } = useAuth();
  const [data, setData] = useState<any>(null);
  const [credits, setCredits] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!user) return;
    Promise.all([
      fetch(`${API_BASE}/sessions/student/${user.id}/analytics`, { headers: getAuthHeaders() }).then(r => r.json()),
      fetch(`${API_BASE}/credits`, { headers: getAuthHeaders() }).then(r => r.json()),
    ])
      .then(([analyticsData, creditsData]) => {
        setData(analyticsData);
        setCredits(creditsData);
      })
      .catch(() => {})
      .finally(() => setLoading(false));
  }, [user, getAuthHeaders]);

  if (loading) {
    return (
      <AppLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary" />
        </div>
      </AppLayout>
    );
  }

  const planType = credits?.plan_type ?? "free";
  if (planType === "practice") {
    return (
      <AppLayout>
        <div className="max-w-2xl mx-auto p-6 md:p-10">
          <h1 className="text-3xl font-bold mb-6">Performance Analytics</h1>
          <Card className="border-amber-500/30">
            <CardContent className="py-12 text-center space-y-4">
              <div className="mx-auto w-16 h-16 rounded-full bg-amber-100 dark:bg-amber-900/30 flex items-center justify-center">
                <Lock className="h-8 w-8 text-amber-600 dark:text-amber-400" />
              </div>
              <h2 className="text-xl font-semibold">Analytics is a Pro Feature</h2>
              <p className="text-muted-foreground max-w-md mx-auto">
                Track your score trends, see subject-wise breakdowns, and identify your strong and weak topics with the Pro plan.
              </p>
              <Link href="/pricing">
                <Button className="mt-2 gap-2">
                  <Crown className="h-4 w-4" /> Upgrade to Pro
                </Button>
              </Link>
            </CardContent>
          </Card>
        </div>
      </AppLayout>
    );
  }

  if (!data || data.total_tests === 0) {
    return (
      <AppLayout>
        <div className="max-w-4xl mx-auto p-6 md:p-10">
          <h1 className="text-3xl font-bold mb-4">Analytics</h1>
          <Card>
            <CardContent className="py-12 text-center">
              <BarChart3 className="h-12 w-12 mx-auto text-muted-foreground mb-4" />
              <p className="text-lg font-medium">No test data yet</p>
              <p className="text-muted-foreground mt-1">Take your first test to see analytics here.</p>
              <Link href="/tests">
                <button className="mt-4 px-4 py-2 bg-primary text-primary-foreground rounded-md text-sm font-medium">Start a Test</button>
              </Link>
            </CardContent>
          </Card>
        </div>
      </AppLayout>
    );
  }

  const { total_tests, overall_accuracy, overall_speed, trends, subject_breakdown, topic_breakdown, weak_topics, strong_topics, improvement, topic_subject_map } = data;

  const SUBJECT_ORDER = ["Mathematics", "Physics", "Chemistry"];
  const tsMap: Record<string, string> = topic_subject_map ?? {};
  if (topic_breakdown) {
    for (const t of topic_breakdown) {
      if (t.subject && !tsMap[t.topic]) tsMap[t.topic] = t.subject;
    }
  }

  function groupTopicsBySubject(topics: string[]): Record<string, string[]> {
    const grouped: Record<string, string[]> = {};
    for (const t of topics) {
      const subj = tsMap[t] ?? "Other";
      if (!grouped[subj]) grouped[subj] = [];
      grouped[subj].push(t);
    }
    const ordered: Record<string, string[]> = {};
    for (const s of SUBJECT_ORDER) { if (grouped[s]) { ordered[s] = grouped[s]; delete grouped[s]; } }
    for (const s of Object.keys(grouped)) { ordered[s] = grouped[s]; }
    return ordered;
  }

  function groupTopicBreakdownBySubject(): Record<string, any[]> {
    const grouped: Record<string, any[]> = {};
    for (const t of (topic_breakdown ?? [])) {
      const subj = t.subject ?? tsMap[t.topic] ?? "Other";
      if (!grouped[subj]) grouped[subj] = [];
      grouped[subj].push(t);
    }
    const ordered: Record<string, any[]> = {};
    for (const s of SUBJECT_ORDER) { if (grouped[s]) { ordered[s] = grouped[s]; delete grouped[s]; } }
    for (const s of Object.keys(grouped)) { ordered[s] = grouped[s]; }
    return ordered;
  }

  const groupedStrong = groupTopicsBySubject(strong_topics ?? []);
  const groupedWeak = groupTopicsBySubject(weak_topics ?? []);
  const groupedTopicBreakdown = groupTopicBreakdownBySubject();

  return (
    <AppLayout>
      <div className="max-w-6xl mx-auto p-4 sm:p-6 md:p-10 space-y-6 sm:space-y-8">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h1 className="text-2xl sm:text-3xl font-bold tracking-tight">Performance Analytics</h1>
          <Link href="/how-analytics">
            <button className="inline-flex items-center gap-1.5 text-xs sm:text-sm text-muted-foreground hover:text-foreground transition-colors cursor-pointer">
              <HelpCircle className="h-4 w-4" /> How is this calculated?
            </button>
          </Link>
        </div>

        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <Card>
            <CardContent className="pt-6">
              <div className="text-sm text-muted-foreground mb-1">Tests Taken</div>
              <div className="text-3xl font-bold">{total_tests}</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="pt-6">
              <div className="text-sm text-muted-foreground mb-1 flex items-center gap-1"><Target className="h-3.5 w-3.5" /> Accuracy</div>
              <div className="text-3xl font-bold">{overall_accuracy}%</div>
              {improvement && (
                <div className={`text-xs flex items-center gap-1 mt-1 ${improvement.accuracy_change >= 0 ? "text-green-600" : "text-red-500"}`}>
                  {improvement.accuracy_change >= 0 ? <TrendingUp className="h-3 w-3" /> : <TrendingDown className="h-3 w-3" />}
                  {improvement.accuracy_change >= 0 ? "+" : ""}{improvement.accuracy_change.toFixed(1)}% vs last
                </div>
              )}
            </CardContent>
          </Card>
          <Card>
            <CardContent className="pt-6">
              <div className="text-sm text-muted-foreground mb-1 flex items-center gap-1"><Clock className="h-3.5 w-3.5" /> Avg Speed</div>
              <div className="text-3xl font-bold">{overall_speed}s</div>
              <div className="text-xs text-muted-foreground mt-1">per question</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="pt-6">
              <div className="text-sm text-muted-foreground mb-1">Weak Areas</div>
              <div className="text-3xl font-bold">{weak_topics?.length ?? 0}</div>
              <div className="text-xs text-muted-foreground mt-1">topics to improve</div>
            </CardContent>
          </Card>
        </div>

        <div className="grid lg:grid-cols-2 gap-6">
          <Card>
            <CardHeader><CardTitle className="text-lg">Score Trend</CardTitle></CardHeader>
            <CardContent>
              <div className="space-y-3">
                {trends.map((t: any, i: number) => (
                  <div key={t.session_id} className="flex items-center gap-3">
                    <div className="text-xs text-muted-foreground w-16 shrink-0">Test {i + 1}</div>
                    <Progress value={t.accuracy} className="flex-1" />
                    <div className="text-sm font-medium w-12 text-right">{t.accuracy.toFixed(0)}%</div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader><CardTitle className="text-lg">Subject Breakdown</CardTitle></CardHeader>
            <CardContent>
              <div className="space-y-4">
                {subject_breakdown.map((s: any) => (
                  <div key={s.subject}>
                    <div className="flex justify-between text-sm mb-1">
                      <span className="font-medium">{s.subject}</span>
                      <span className="text-muted-foreground">{s.accuracy}% ({s.correct}/{s.total_questions})</span>
                    </div>
                    <Progress value={s.accuracy} className={s.accuracy >= 70 ? "[&>div]:bg-green-500" : s.accuracy >= 40 ? "[&>div]:bg-yellow-500" : "[&>div]:bg-red-500"} />
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>

        <div className="grid lg:grid-cols-2 gap-6">
          <Card className="border-green-500/20 bg-green-500/5">
            <CardHeader><CardTitle className="text-lg flex items-center gap-2 text-green-700 dark:text-green-400"><TrendingUp className="h-4 w-4" /> Strong Topics</CardTitle></CardHeader>
            <CardContent>
              {strong_topics && strong_topics.length > 0 ? (
                <div className="max-h-48 overflow-y-auto space-y-3 pr-1">
                  {Object.entries(groupedStrong).map(([subj, topics]) => (
                    <div key={subj}>
                      <p className="text-xs font-semibold text-green-700/70 dark:text-green-400/70 uppercase tracking-wide mb-1.5">{subj}</p>
                      <div className="flex flex-wrap gap-1.5">
                        {(topics as string[]).map((t: string) => (
                          <Badge key={t} variant="secondary" className="bg-green-100 dark:bg-green-900/30 text-green-800 dark:text-green-300 border border-green-200 dark:border-green-800/50">{t}</Badge>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              ) : <p className="text-sm text-muted-foreground">Take more tests to identify strong topics</p>}
            </CardContent>
          </Card>

          <Card className="border-red-500/20 bg-red-500/5">
            <CardHeader><CardTitle className="text-lg flex items-center gap-2 text-red-700 dark:text-red-400"><TrendingDown className="h-4 w-4" /> Focus Areas</CardTitle></CardHeader>
            <CardContent>
              {weak_topics && weak_topics.length > 0 ? (
                <div className="max-h-48 overflow-y-auto space-y-3 pr-1">
                  {Object.entries(groupedWeak).map(([subj, topics]) => (
                    <div key={subj}>
                      <p className="text-xs font-semibold text-red-700/70 dark:text-red-400/70 uppercase tracking-wide mb-1.5">{subj}</p>
                      <div className="flex flex-wrap gap-1.5">
                        {(topics as string[]).map((t: string) => (
                          <Badge key={t} variant="secondary" className="bg-red-100 dark:bg-red-900/30 text-red-800 dark:text-red-300 border border-red-200 dark:border-red-800/50">{t}</Badge>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              ) : <p className="text-sm text-muted-foreground">No weak areas identified yet</p>}
            </CardContent>
          </Card>
        </div>

        {topic_breakdown && topic_breakdown.length > 0 && (
          <Card>
            <CardHeader><CardTitle className="text-lg flex items-center gap-2"><Target className="h-4 w-4" /> Topic-wise Performance</CardTitle></CardHeader>
            <CardContent>
              <div className="max-h-72 overflow-y-auto space-y-5 pr-1">
                {Object.entries(groupedTopicBreakdown).map(([subj, topics]) => (
                  <div key={subj}>
                    <p className="text-xs font-semibold text-muted-foreground uppercase tracking-wide mb-2">{subj}</p>
                    <div className="space-y-2">
                      {(topics as any[]).map((t: any) => {
                        const pct = t.accuracy;
                        return (
                          <div key={t.topic} className="flex items-center gap-3">
                            <span className="text-sm font-medium flex-1 min-w-0 truncate">{t.topic}</span>
                            <div className="w-24 h-2 rounded-full bg-secondary overflow-hidden flex-shrink-0">
                              <div
                                className={`h-full rounded-full transition-all ${pct >= 75 ? "bg-green-500" : pct >= 50 ? "bg-amber-500" : "bg-red-500"}`}
                                style={{ width: `${pct}%` }}
                              />
                            </div>
                            <span className={`text-xs font-bold w-16 text-right flex-shrink-0 ${pct >= 75 ? "text-green-600" : pct >= 50 ? "text-amber-600" : "text-red-500"}`}>
                              {t.correct}/{t.total} ({pct}%)
                            </span>
                          </div>
                        );
                      })}
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        )}

      </div>
    </AppLayout>
  );
}
