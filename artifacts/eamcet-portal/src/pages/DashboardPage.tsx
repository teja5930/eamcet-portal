import { useEffect, useState } from "react";
import { Link } from "wouter";
import { useAuth } from "@/contexts/AuthContext";
import AppLayout from "@/components/AppLayout";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Zap, Target, TrendingUp, TrendingDown, CreditCard, Lock, Milestone, ArrowUpRight, Minus, Crown, Sparkles } from "lucide-react";

import { API_BASE } from "@/lib/utils";

const SUBJECTS = [
  { name: "Mathematics", icon: "📐", color: "bg-blue-500/10 border-blue-500/20", accent: "text-blue-600", bar: "bg-blue-500" },
  { name: "Physics", icon: "⚡", color: "bg-orange-500/10 border-orange-500/20", accent: "text-orange-600", bar: "bg-orange-500" },
  { name: "Chemistry", icon: "🧪", color: "bg-green-500/10 border-green-500/20", accent: "text-green-600", bar: "bg-green-500" },
];

function formatDate(dateStr: string) {
  return new Date(dateStr).toLocaleDateString("en-IN", { day: "numeric", month: "short" });
}

export default function DashboardPage() {
  const { user, getAuthHeaders, refreshSession } = useAuth();
  const [credits, setCredits] = useState<any>(null);
  const [analytics, setAnalytics] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  const displayName = user?.user_metadata?.full_name || user?.email?.split("@")[0] || "Student";

  useEffect(() => {
    async function getFreshHeaders() {
      let headers = getAuthHeaders();
      if (!headers.Authorization) {
        const fresh = await refreshSession();
        if (fresh) headers = { Authorization: `Bearer ${fresh.access_token}` };
      }
      return headers;
    }

    async function load() {
      try {
        let headers = await getFreshHeaders();
        const [credRes, analyticsRes] = await Promise.all([
          fetch(`${API_BASE}/credits`, { headers }),
          fetch(`${API_BASE}/sessions/student/${user?.id}/analytics`, { headers }),
        ]);
        if (credRes.status === 401 || analyticsRes.status === 401) {
          const fresh = await refreshSession();
          if (fresh) {
            headers = { Authorization: `Bearer ${fresh.access_token}` };
            const [credRetry, analyticsRetry] = await Promise.all([
              fetch(`${API_BASE}/credits`, { headers }),
              fetch(`${API_BASE}/sessions/student/${user?.id}/analytics`, { headers }),
            ]);
            if (credRetry.ok) setCredits(await credRetry.json());
            if (analyticsRetry.ok) setAnalytics(await analyticsRetry.json());
          }
        } else {
          if (credRes.ok) {
            setCredits(await credRes.json());
          } else {
            const initRes = await fetch(`${API_BASE}/credits/init`, {
              method: "POST",
              headers: { "Content-Type": "application/json", ...headers },
            });
            if (initRes.ok) setCredits(await initRes.json());
          }
          if (analyticsRes.ok) setAnalytics(await analyticsRes.json());
        }
      } catch {}
      setLoading(false);
    }
    if (user) load();
  }, [user]);

  const testsRemaining = credits?.tests_remaining ?? credits?.tests_total ?? 0;
  const planType = credits?.plan_type ?? "free";
  const isPro = planType === "pro";
  const trends = analytics?.trends ?? [];

  function getSubjectTrends(subjectName: string) {
    return trends
      .filter((t: any) => t.subject_scores && t.subject_scores[subjectName])
      .map((t: any) => {
        const ss = t.subject_scores[subjectName];
        const accuracy = ss.total > 0 ? Math.round((ss.correct / ss.total) * 100) : 0;
        return { date: t.date, accuracy, session_id: t.session_id };
      });
  }

  function getSubjectImprovement(subjectName: string) {
    const st = getSubjectTrends(subjectName);
    if (st.length < 2) return null;
    return st[st.length - 1].accuracy - st[st.length - 2].accuracy;
  }

  return (
    <AppLayout>
      <div className="max-w-6xl mx-auto p-4 sm:p-6 md:p-10 space-y-6 sm:space-y-8">
        <div className="space-y-3">
          <div className="flex flex-wrap items-center gap-2">
            <h1 className="text-2xl sm:text-3xl font-bold tracking-tight">Welcome back, {displayName}</h1>
            {isPro ? (
              <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-bold bg-gradient-to-r from-amber-400 to-yellow-500 text-amber-950 shadow-sm">
                <Crown className="h-3.5 w-3.5" /> PRO
              </span>
            ) : planType === "practice" ? (
              <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-bold bg-gradient-to-r from-violet-500 to-purple-600 text-white shadow-sm">
                <Sparkles className="h-3.5 w-3.5" /> PRACTICE
              </span>
            ) : (
              <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-medium bg-muted text-muted-foreground border border-border">
                FREE
              </span>
            )}
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <p className="text-muted-foreground text-sm flex-1 min-w-[150px]">Ready to continue your preparation?</p>
            <div className="flex items-center gap-2">
              <Badge variant={testsRemaining > 5 ? "default" : testsRemaining > 0 ? "secondary" : "destructive"} className="text-sm px-3 py-1">
                {testsRemaining} tests left
              </Badge>
              {credits && credits.plan_type !== "pro" && (
                <Link href="/pricing">
                  <Button size="sm" variant="outline" className="text-xs">
                    <CreditCard className="h-3.5 w-3.5 mr-1" /> Upgrade
                  </Button>
                </Link>
              )}
            </div>
          </div>
        </div>

        <Card className="bg-primary/5 border-primary/20">
          <CardHeader>
            <CardTitle className="flex items-center gap-2"><Zap className="h-5 w-5" /> Start a Test</CardTitle>
            <CardDescription>Choose from Mock Test, Subject Practice, Topic Drill, or Custom Test</CardDescription>
          </CardHeader>
          <CardContent>
            <Link href="/tests">
              <Button size="lg" className="w-full sm:w-auto">Choose Test Mode →</Button>
            </Link>
          </CardContent>
        </Card>

        <div>
          <h2 className="text-xl font-semibold mb-4">Subject Performance</h2>
          <div className="grid sm:grid-cols-3 gap-4">
            {SUBJECTS.map((subject) => {
              const subjectData = analytics?.subject_breakdown?.find((s: any) => s.subject === subject.name);
              const improvement = getSubjectImprovement(subject.name);
              const accuracy = subjectData?.accuracy ?? 0;

              return (
                <Card key={subject.name} className={subject.color}>
                  <CardContent className="pt-6 pb-5">
                    <div className="flex items-start justify-between mb-3">
                      <div className="text-3xl">{subject.icon}</div>
                      {improvement !== null && (
                        <div className={`flex items-center gap-0.5 text-xs font-semibold px-2 py-0.5 rounded-full ${
                          improvement > 0 ? "bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400" :
                          improvement < 0 ? "bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400" :
                          "bg-gray-100 text-gray-600 dark:bg-gray-800 dark:text-gray-400"
                        }`}>
                          {improvement > 0 ? <TrendingUp className="h-3 w-3" /> : improvement < 0 ? <TrendingDown className="h-3 w-3" /> : <Minus className="h-3 w-3" />}
                          {improvement > 0 ? "+" : ""}{improvement}%
                        </div>
                      )}
                    </div>
                    <div className="font-semibold text-lg">{subject.name}</div>
                    {subjectData ? (
                      <>
                        <div className="flex items-baseline gap-2 mt-1">
                          <span className={`text-2xl font-bold ${subject.accent}`}>{accuracy}%</span>
                          <span className="text-xs text-muted-foreground">{subjectData.correct}/{subjectData.total_questions} correct</span>
                        </div>
                        <div className="w-full h-2 rounded-full bg-secondary mt-3 overflow-hidden">
                          <div className={`h-full rounded-full transition-all duration-500 ${subject.bar}`} style={{ width: `${accuracy}%` }} />
                        </div>
                      </>
                    ) : (
                      <div className="text-sm text-muted-foreground mt-1">No data yet</div>
                    )}
                  </CardContent>
                </Card>
              );
            })}
          </div>
        </div>

        {isPro && trends.length > 0 ? (
          <div>
            <div className="flex items-center gap-2 mb-4">
              <Milestone className="h-5 w-5 text-primary" />
              <h2 className="text-xl font-semibold">Your Journey</h2>
            </div>

            <Card>
              <CardContent className="pt-6">
                <div className="flex items-center gap-6 mb-6">
                  <div>
                    <div className="text-xs text-muted-foreground uppercase tracking-wide">First Test</div>
                    <div className="text-2xl font-bold">{trends[0].accuracy.toFixed(0)}%</div>
                    <div className="text-xs text-muted-foreground">{formatDate(trends[0].date)}</div>
                  </div>
                  <div className="flex-1 flex items-center gap-2">
                    <div className="flex-1 h-px bg-border" />
                    <ArrowUpRight className={`h-5 w-5 ${trends[trends.length - 1].accuracy >= trends[0].accuracy ? "text-green-500" : "text-red-500"}`} />
                    <div className="flex-1 h-px bg-border" />
                  </div>
                  <div className="text-right">
                    <div className="text-xs text-muted-foreground uppercase tracking-wide">Latest</div>
                    <div className="text-2xl font-bold">{trends[trends.length - 1].accuracy.toFixed(0)}%</div>
                    <div className="text-xs text-muted-foreground">{formatDate(trends[trends.length - 1].date)}</div>
                  </div>
                </div>

                <div className="relative">
                  <div className="flex items-end gap-1 h-32">
                    {trends.map((t: any, i: number) => {
                      const pct = t.accuracy;
                      const isLatest = i === trends.length - 1;
                      return (
                        <div key={t.session_id} className="flex-1 flex flex-col items-center gap-1 group relative">
                          <div className="absolute -top-6 left-1/2 -translate-x-1/2 bg-card border shadow-sm rounded px-1.5 py-0.5 text-[10px] font-bold opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none whitespace-nowrap z-10">
                            {pct.toFixed(0)}% — {formatDate(t.date)}
                          </div>
                          <div
                            className={`w-full rounded-t transition-all duration-300 ${
                              isLatest ? "bg-primary" : pct >= 75 ? "bg-green-400" : pct >= 50 ? "bg-amber-400" : "bg-red-400"
                            } group-hover:opacity-80`}
                            style={{ height: `${Math.max(pct, 5)}%` }}
                          />
                        </div>
                      );
                    })}
                  </div>
                  <div className="flex justify-between mt-2 text-[10px] text-muted-foreground">
                    <span>{formatDate(trends[0].date)}</span>
                    <span>{formatDate(trends[trends.length - 1].date)}</span>
                  </div>
                </div>

                {SUBJECTS.map((subject) => {
                  const st = getSubjectTrends(subject.name);
                  if (st.length < 2) return null;
                  const first = st[0].accuracy;
                  const last = st[st.length - 1].accuracy;
                  const change = last - first;
                  return (
                    <div key={subject.name} className="flex items-center gap-3 mt-4 pt-4 border-t border-border/50">
                      <span className="text-lg">{subject.icon}</span>
                      <span className="text-sm font-medium flex-1">{subject.name}</span>
                      <span className="text-sm text-muted-foreground">{first}%</span>
                      <div className="w-16 flex items-center justify-center">
                        <ArrowUpRight className={`h-3.5 w-3.5 ${change >= 0 ? "text-green-500" : "text-red-500 rotate-90"}`} />
                      </div>
                      <span className="text-sm font-bold">{last}%</span>
                      <Badge variant={change >= 0 ? "default" : "destructive"} className="text-xs ml-2">
                        {change >= 0 ? "+" : ""}{change}%
                      </Badge>
                    </div>
                  );
                })}
              </CardContent>
            </Card>
          </div>
        ) : !isPro && analytics?.total_tests > 0 ? (
          <Card className="border-primary/20 bg-gradient-to-r from-primary/5 to-transparent">
            <CardContent className="py-6 sm:py-8 flex flex-col sm:flex-row items-start sm:items-center gap-4 sm:gap-6">
              <div className="flex-shrink-0 hidden sm:block">
                <Milestone className="h-10 w-10 text-primary/50" />
              </div>
              <div className="flex-1">
                <h3 className="font-semibold text-lg flex items-center gap-2">
                  <Milestone className="h-5 w-5 text-primary/50 sm:hidden" />
                  Unlock Your Journey
                </h3>
                <p className="text-sm text-muted-foreground mt-1">
                  Upgrade to Pro to see your full progress timeline — track how you've improved test by test, subject by subject, from day one.
                </p>
              </div>
              <Link href="/pricing">
                <Button variant="outline" size="sm" className="w-full sm:w-auto">
                  <Lock className="h-3.5 w-3.5 mr-1.5" /> Go Pro
                </Button>
              </Link>
            </CardContent>
          </Card>
        ) : null}
      </div>
    </AppLayout>
  );
}
