import { useEffect, useState } from "react";
import { Link } from "wouter";
import { useAuth } from "@/contexts/AuthContext";
import AppLayout from "@/components/AppLayout";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { History, ChevronRight, Lock, Crown } from "lucide-react";

import { API_BASE } from "@/lib/utils";

export default function HistoryPage() {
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
        <div className="max-w-2xl mx-auto p-4 sm:p-6 md:p-10">
          <h1 className="text-2xl sm:text-3xl font-bold mb-6 flex items-center gap-3">
            <History className="h-6 w-6 sm:h-7 sm:w-7 text-primary" /> Test History
          </h1>
          <Card className="border-amber-500/30">
            <CardContent className="py-12 text-center space-y-4">
              <div className="mx-auto w-16 h-16 rounded-full bg-amber-100 dark:bg-amber-900/30 flex items-center justify-center">
                <Lock className="h-8 w-8 text-amber-600 dark:text-amber-400" />
              </div>
              <h2 className="text-xl font-semibold">History is a Pro Feature</h2>
              <p className="text-muted-foreground max-w-md mx-auto">
                Review all your past tests, see score trends over time, and track your preparation progress with the Pro plan.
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

  const trends = data?.trends ?? [];

  return (
    <AppLayout>
      <div className="max-w-4xl mx-auto p-4 sm:p-6 md:p-10 space-y-6">
        <h1 className="text-2xl sm:text-3xl font-bold tracking-tight flex items-center gap-3">
          <History className="h-6 w-6 sm:h-7 sm:w-7 text-primary" /> Test History
        </h1>

        {trends.length === 0 ? (
          <Card>
            <CardContent className="py-12 text-center">
              <History className="h-12 w-12 mx-auto text-muted-foreground mb-4" />
              <p className="text-lg font-medium">No tests taken yet</p>
              <p className="text-muted-foreground mt-1">Your completed tests will appear here.</p>
              <Link href="/tests">
                <button className="mt-4 px-4 py-2 bg-primary text-primary-foreground rounded-md text-sm font-medium">Start a Test</button>
              </Link>
            </CardContent>
          </Card>
        ) : (
          <div className="space-y-2">
            {trends.slice().reverse().map((t: any, i: number) => {
              const pct = t.accuracy;
              return (
                <Link key={t.session_id} href={`/report/${t.session_id}`}>
                  <div className="flex items-center gap-3 sm:gap-4 p-3 sm:p-4 rounded-lg border hover:bg-accent cursor-pointer transition-colors group">
                    <div className="flex-shrink-0 w-9 h-9 sm:w-10 sm:h-10 rounded-full bg-primary/10 flex items-center justify-center text-xs sm:text-sm font-bold text-primary">
                      {trends.length - i}
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="text-sm font-medium">Test {trends.length - i}</div>
                      <div className="text-[11px] sm:text-xs text-muted-foreground">{new Date(t.date).toLocaleDateString("en-IN", { day: "numeric", month: "short" })} {new Date(t.date).toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit" })}</div>
                    </div>
                    <div className="flex items-center gap-1.5 sm:gap-2 shrink-0">
                      <Badge variant={pct >= 75 ? "default" : pct >= 50 ? "secondary" : "destructive"} className="text-xs">
                        {pct.toFixed(0)}%
                      </Badge>
                      <span className="text-[10px] sm:text-xs text-muted-foreground hidden sm:inline">{t.speed.toFixed(1)}s/q</span>
                      <ChevronRight className="h-4 w-4 text-muted-foreground group-hover:text-foreground transition-colors" />
                    </div>
                  </div>
                </Link>
              );
            })}
          </div>
        )}
      </div>
    </AppLayout>
  );
}
