import { useEffect, useState } from "react";
import { useRoute, Link } from "wouter";
import { useAuth } from "@/contexts/AuthContext";
import AppLayout from "@/components/AppLayout";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { CheckCircle2, XCircle, Clock, Target, BrainCircuit, Lightbulb, TrendingUp, TrendingDown, Minus, ChevronDown, ChevronRight } from "lucide-react";

import { API_BASE } from "@/lib/utils";

type ExplanationMap = Record<string, string | "loading" | "error">;

async function fetchExplanation(response: any, authHeaders: Record<string, string>): Promise<string> {
  try {
    const res = await fetch(`${API_BASE}/explain`, {
      method: "POST",
      headers: { "Content-Type": "application/json", ...authHeaders },
      body: JSON.stringify({
        question_id: response.question_id,
        question: response.actual_question,
        options: response.options,
        correct_answer: response.correct_answer,
        selected_option: response.selected_option,
        topic: response.topic,
      }),
    });
    const data = await res.json();
    return data.explanation ?? "Could not generate explanation.";
  } catch {
    return "Could not load explanation. Please review this topic in your study material.";
  }
}

export default function ReportPage() {
  const [, params] = useRoute("/report/:sessionId");
  const sessionId = params?.sessionId || "";
  const { getAuthHeaders } = useAuth();

  const [report, setReport] = useState<any>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isError, setIsError] = useState(false);

  useEffect(() => {
    if (!sessionId) return;
    fetch(`${API_BASE}/sessions/${sessionId}`, { headers: getAuthHeaders() })
      .then(r => { if (!r.ok) throw new Error(); return r.json(); })
      .then(d => setReport(d))
      .catch(() => setIsError(true))
      .finally(() => setIsLoading(false));
  }, [sessionId, getAuthHeaders]);

  const [explanations, setExplanations] = useState<ExplanationMap>({});
  const [expandedExplanations, setExpandedExplanations] = useState<Record<string, boolean>>({});
  const authHeaders = getAuthHeaders();

  useEffect(() => {
    if (!report) return;
    const wrongResponses = (report.session.responses ?? []).filter(
      (r: any) => !r.is_correct && r.actual_question
    );
    if (wrongResponses.length === 0) return;

    const initial: ExplanationMap = {};
    for (const r of wrongResponses) initial[r.question_id] = "loading";
    setExplanations(initial);

    wrongResponses.forEach(async (r: any) => {
      const explanation = await fetchExplanation(r, authHeaders);
      setExplanations(prev => ({ ...prev, [r.question_id]: explanation }));
    });
  }, [report]);

  const toggleExplanation = (questionId: string) => {
    setExpandedExplanations(prev => ({ ...prev, [questionId]: !prev[questionId] }));
  };

  if (isLoading) {
    return (
      <AppLayout>
        <div className="p-6 space-y-6">
          <Skeleton className="h-10 w-48" />
          <div className="grid md:grid-cols-4 gap-4">
            {[...Array(4)].map((_, i) => <Skeleton key={i} className="h-32 rounded-xl" />)}
          </div>
          <Skeleton className="h-[400px] rounded-xl" />
        </div>
      </AppLayout>
    );
  }

  if (isError || !report) {
    return (
      <AppLayout>
        <div className="flex flex-col items-center justify-center min-h-[60vh] p-4 text-center">
          <h2 className="text-2xl font-bold mb-2">Report not found</h2>
          <p className="text-muted-foreground mb-6">We couldn't load the performance report for this session.</p>
          <Link href="/dashboard"><Button>Return to Dashboard</Button></Link>
        </div>
      </AppLayout>
    );
  }

  const { session, accuracy_percent, avg_time_per_question, strong_topics, weak_topics, subject_scores, comparison } = report as any;
  const wrongCount = (session.responses ?? []).filter((r: any) => !r.is_correct).length;
  const unansweredCount = (session.responses ?? []).filter((r: any) => r.selected_option === 0).length;

  const SUBJECT_ORDER = ["Mathematics", "Physics", "Chemistry"];

  const topicSubjectMap: Record<string, string> = {};
  const topicScores: Record<string, { correct: number; total: number }> = {};
  for (const r of session.responses ?? []) {
    const subj = r.subject ?? "Unknown";
    const topic = r.topic;
    if (topic) {
      topicSubjectMap[topic] = subj;
      if (!topicScores[topic]) topicScores[topic] = { correct: 0, total: 0 };
      topicScores[topic].total += 1;
      if (r.is_correct) topicScores[topic].correct += 1;
    }
  }

  function groupBySubject(topics: string[]): Record<string, string[]> {
    const grouped: Record<string, string[]> = {};
    for (const t of topics) {
      const subj = topicSubjectMap[t] ?? "Other";
      if (!grouped[subj]) grouped[subj] = [];
      grouped[subj].push(t);
    }
    const ordered: Record<string, string[]> = {};
    for (const s of SUBJECT_ORDER) {
      if (grouped[s]) { ordered[s] = grouped[s]; delete grouped[s]; }
    }
    for (const s of Object.keys(grouped)) { ordered[s] = grouped[s]; }
    return ordered;
  }

  function groupTopicScoresBySubject(): Record<string, { topic: string; correct: number; total: number }[]> {
    const grouped: Record<string, { topic: string; correct: number; total: number }[]> = {};
    for (const [topic, scores] of Object.entries(topicScores)) {
      const subj = topicSubjectMap[topic] ?? "Other";
      if (!grouped[subj]) grouped[subj] = [];
      grouped[subj].push({ topic, ...scores });
    }
    const ordered: Record<string, { topic: string; correct: number; total: number }[]> = {};
    for (const s of SUBJECT_ORDER) {
      if (grouped[s]) { ordered[s] = grouped[s]; delete grouped[s]; }
    }
    for (const s of Object.keys(grouped)) { ordered[s] = grouped[s]; }
    return ordered;
  }

  const groupedStrong = groupBySubject(strong_topics);
  const groupedWeak = groupBySubject(weak_topics);
  const groupedTopicScores = groupTopicScoresBySubject();

  return (
    <AppLayout>
      <div className="max-w-5xl mx-auto p-4 sm:p-6 lg:p-8 space-y-8">
        <h1 className="text-3xl font-bold tracking-tight">Performance Report</h1>
        {/* Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <Card>
            <CardContent className="p-6">
              <div className="text-sm font-medium text-muted-foreground mb-2 flex items-center gap-2">
                <Target className="h-4 w-4" /> Score
              </div>
              <div className="text-3xl font-bold">
                {session.total_score}
                <span className="text-lg font-medium text-muted-foreground"> / {session.responses.length}</span>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <div className="text-sm font-medium text-muted-foreground mb-2 flex items-center gap-2">
                <BrainCircuit className="h-4 w-4" /> Accuracy
              </div>
              <div className="text-3xl font-bold text-primary">{accuracy_percent.toFixed(1)}%</div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <div className="text-sm font-medium text-muted-foreground mb-2 flex items-center gap-2">
                <Clock className="h-4 w-4" /> Avg Speed
              </div>
              <div className="text-3xl font-bold">
                {avg_time_per_question.toFixed(1)}s
                <span className="text-sm font-medium text-muted-foreground"> / q</span>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="p-6">
              <div className="text-sm font-medium text-muted-foreground mb-2">Total Time</div>
              <div className="text-3xl font-bold">
                {Math.floor(session.total_time_seconds / 60)}m {session.total_time_seconds % 60}s
              </div>
            </CardContent>
          </Card>
        </div>

        {unansweredCount > 0 && (
          <div className="flex items-center gap-2 px-4 py-3 rounded-lg bg-amber-50 border border-amber-200 text-amber-800 text-sm">
            <Clock className="h-4 w-4 flex-shrink-0" />
            <span>{unansweredCount} question{unansweredCount > 1 ? "s were" : " was"} left unanswered (marked incorrect)</span>
          </div>
        )}

        {/* Progress vs Previous Session */}
        {comparison ? (
          <Card className="border-border/50">
            <CardHeader className="pb-4">
              <CardTitle className="flex items-center gap-2">
                {comparison.accuracy_change >= 0
                  ? <TrendingUp className="h-5 w-5 text-green-500" />
                  : <TrendingDown className="h-5 w-5 text-red-500" />}
                Progress vs Last Session
              </CardTitle>
              <CardDescription>How you performed compared to your previous attempt</CardDescription>
            </CardHeader>
            <CardContent className="space-y-5">
              <div className="grid grid-cols-2 gap-3">
                <div className={`p-4 rounded-lg border ${comparison.accuracy_change >= 0 ? "border-green-200 bg-green-50 dark:bg-green-950/20 dark:border-green-800" : "border-red-200 bg-red-50 dark:bg-red-950/20 dark:border-red-800"}`}>
                  <p className="text-xs font-medium text-muted-foreground mb-1">Accuracy</p>
                  <div className="flex items-center gap-1.5">
                    {comparison.accuracy_change > 0
                      ? <TrendingUp className="h-4 w-4 text-green-600" />
                      : comparison.accuracy_change < 0
                      ? <TrendingDown className="h-4 w-4 text-red-500" />
                      : <Minus className="h-4 w-4 text-muted-foreground" />}
                    <span className={`text-lg font-bold ${comparison.accuracy_change > 0 ? "text-green-700 dark:text-green-400" : comparison.accuracy_change < 0 ? "text-red-600 dark:text-red-400" : "text-muted-foreground"}`}>
                      {comparison.accuracy_change > 0 ? "+" : ""}{comparison.accuracy_change.toFixed(1)}%
                    </span>
                  </div>
                </div>
                <div className={`p-4 rounded-lg border ${comparison.speed_change <= 0 ? "border-green-200 bg-green-50 dark:bg-green-950/20 dark:border-green-800" : "border-red-200 bg-red-50 dark:bg-red-950/20 dark:border-red-800"}`}>
                  <p className="text-xs font-medium text-muted-foreground mb-1">Avg Speed / Q</p>
                  <div className="flex items-center gap-1.5">
                    {comparison.speed_change < 0
                      ? <TrendingUp className="h-4 w-4 text-green-600" />
                      : comparison.speed_change > 0
                      ? <TrendingDown className="h-4 w-4 text-red-500" />
                      : <Minus className="h-4 w-4 text-muted-foreground" />}
                    <span className={`text-lg font-bold ${comparison.speed_change < 0 ? "text-green-700 dark:text-green-400" : comparison.speed_change > 0 ? "text-red-600 dark:text-red-400" : "text-muted-foreground"}`}>
                      {comparison.speed_change > 0 ? "+" : ""}{comparison.speed_change.toFixed(1)}s
                    </span>
                  </div>
                </div>
              </div>

              {Object.keys(comparison.subject_comparison ?? {}).length > 0 && (
                <div>
                  <p className="text-sm font-semibold text-foreground mb-2">Subject Breakdown</p>
                  <div className="space-y-2">
                    {Object.entries(comparison.subject_comparison as Record<string, any>).map(([subj, info]) => {
                      const currPct = info.current?.total > 0 ? Math.round((info.current.correct / info.current.total) * 100) : 0;
                      const change = info.percent_change;
                      return (
                        <div key={subj} className="flex items-center gap-3 p-3 rounded-md bg-muted/30">
                          <span className="text-sm font-medium flex-1">{subj}</span>
                          <span className="text-sm text-muted-foreground">{info.current.correct}/{info.current.total} ({currPct}%)</span>
                          {change != null && (
                            <span className={`text-xs font-bold px-2 py-0.5 rounded-full ${change > 0 ? "bg-green-100 text-green-700 dark:bg-green-900/40 dark:text-green-400" : change < 0 ? "bg-red-100 text-red-700 dark:bg-red-900/40 dark:text-red-400" : "bg-secondary text-muted-foreground"}`}>
                              {change > 0 ? "+" : ""}{change.toFixed(0)}%
                            </span>
                          )}
                        </div>
                      );
                    })}
                  </div>
                </div>
              )}

              {comparison.new_strong_topics?.length > 0 && (
                <div>
                  <p className="text-sm font-semibold text-green-700 dark:text-green-400 mb-2 flex items-center gap-1.5">
                    <CheckCircle2 className="h-4 w-4" /> Improved — no longer weak
                  </p>
                  <div className="flex flex-wrap gap-2">
                    {comparison.new_strong_topics.map((t: string) => (
                      <span key={t} className="text-xs bg-green-100 dark:bg-green-900/30 text-green-800 dark:text-green-300 px-2.5 py-1 rounded-full border border-green-200 dark:border-green-800/50">{t}</span>
                    ))}
                  </div>
                </div>
              )}
              {comparison.still_weak_topics?.length > 0 && (
                <div>
                  <p className="text-sm font-semibold text-red-700 dark:text-red-400 mb-2 flex items-center gap-1.5">
                    <XCircle className="h-4 w-4" /> Still needs work
                  </p>
                  <div className="flex flex-wrap gap-2">
                    {comparison.still_weak_topics.map((t: string) => (
                      <span key={t} className="text-xs bg-red-100 dark:bg-red-900/30 text-red-800 dark:text-red-300 px-2.5 py-1 rounded-full border border-red-200 dark:border-red-800/50">{t}</span>
                    ))}
                  </div>
                </div>
              )}
            </CardContent>
          </Card>
        ) : (
          <Card className="border-dashed border-border/50 bg-muted/20">
            <CardContent className="p-5 flex items-center gap-3 text-muted-foreground">
              <Minus className="h-4 w-4 flex-shrink-0" />
              <p className="text-sm">This is your first session — complete another test to see your progress comparison.</p>
            </CardContent>
          </Card>
        )}

        {/* Topic Analysis */}
        <div className="grid md:grid-cols-2 gap-6">
          <Card className="border-green-500/20 bg-green-500/5">
            <CardHeader>
              <CardTitle className="text-green-700 dark:text-green-400">Strong Areas</CardTitle>
              <CardDescription>Topics you've mastered</CardDescription>
            </CardHeader>
            <CardContent>
              {strong_topics.length > 0 ? (
                <div className="max-h-48 overflow-y-auto space-y-3 pr-1">
                  {Object.entries(groupedStrong).map(([subj, topics]) => (
                    <div key={subj}>
                      <p className="text-xs font-semibold text-green-700/70 dark:text-green-400/70 uppercase tracking-wide mb-1.5">{subj}</p>
                      <div className="flex flex-wrap gap-1.5">
                        {(topics as string[]).map((topic: string) => (
                          <span key={topic} className="bg-green-100 dark:bg-green-900/30 text-green-800 dark:text-green-300 px-2.5 py-0.5 rounded-full text-xs font-medium border border-green-200 dark:border-green-800/50">
                            {topic}
                          </span>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-sm text-muted-foreground">Need more data to identify strong topics.</p>
              )}
            </CardContent>
          </Card>

          <Card className="border-red-500/20 bg-red-500/5">
            <CardHeader>
              <CardTitle className="text-red-700 dark:text-red-400">Focus Areas</CardTitle>
              <CardDescription>Topics needing improvement</CardDescription>
            </CardHeader>
            <CardContent>
              {weak_topics.length > 0 ? (
                <div className="max-h-48 overflow-y-auto space-y-3 pr-1">
                  {Object.entries(groupedWeak).map(([subj, topics]) => (
                    <div key={subj}>
                      <p className="text-xs font-semibold text-red-700/70 dark:text-red-400/70 uppercase tracking-wide mb-1.5">{subj}</p>
                      <div className="flex flex-wrap gap-1.5">
                        {(topics as string[]).map((topic: string) => (
                          <span key={topic} className="bg-red-100 dark:bg-red-900/30 text-red-800 dark:text-red-300 px-2.5 py-0.5 rounded-full text-xs font-medium border border-red-200 dark:border-red-800/50">
                            {topic}
                          </span>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-sm text-muted-foreground">No specific weak areas identified yet.</p>
              )}
            </CardContent>
          </Card>
        </div>

        {/* Topic-wise Performance */}
        {Object.keys(topicScores).length > 0 && (
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Target className="h-5 w-5" /> Topic-wise Performance
              </CardTitle>
              <CardDescription>How you scored in each topic</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="max-h-72 overflow-y-auto space-y-5 pr-1">
                {Object.entries(groupedTopicScores).map(([subj, topics]) => (
                  <div key={subj}>
                    <p className="text-xs font-semibold text-muted-foreground uppercase tracking-wide mb-2">{subj}</p>
                    <div className="space-y-2">
                      {(topics as { topic: string; correct: number; total: number }[]).map(({ topic, correct, total }) => {
                        const pct = total > 0 ? Math.round((correct / total) * 100) : 0;
                        return (
                          <div key={topic} className="flex items-center gap-3">
                            <span className="text-sm font-medium flex-1 min-w-0 truncate">{topic}</span>
                            <div className="w-24 h-2 rounded-full bg-secondary overflow-hidden flex-shrink-0">
                              <div
                                className={`h-full rounded-full transition-all ${pct >= 75 ? "bg-green-500" : pct >= 50 ? "bg-amber-500" : "bg-red-500"}`}
                                style={{ width: `${pct}%` }}
                              />
                            </div>
                            <span className={`text-xs font-bold w-16 text-right flex-shrink-0 ${pct >= 75 ? "text-green-600" : pct >= 50 ? "text-amber-600" : "text-red-500"}`}>
                              {correct}/{total} ({pct}%)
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

        {/* Question Breakdown */}
        <Card>
          <CardHeader>
            <CardTitle>Question Breakdown</CardTitle>
            <CardDescription>
              {wrongCount > 0
                ? `AI solutions available for your ${wrongCount} incorrect answer${wrongCount > 1 ? "s" : ""} — click to expand`
                : "Detailed review of all your responses"}
            </CardDescription>
          </CardHeader>
          <CardContent className="p-0">
            <div className="divide-y divide-border/50">
              {(session.responses ?? []).map((response: any, idx: number) => {
                const isUnanswered = response.selected_option === 0;
                const isExpanded = expandedExplanations[response.question_id] ?? false;
                const explanationStatus = explanations[response.question_id];

                return (
                  <div key={response.question_id} className="p-4 sm:p-6 space-y-3">
                    <div className="flex items-start gap-3">
                      <div className="mt-0.5 flex-shrink-0">
                        {response.is_correct
                          ? <CheckCircle2 className="h-5 w-5 text-green-500" />
                          : isUnanswered
                          ? <Clock className="h-5 w-5 text-amber-500" />
                          : <XCircle className="h-5 w-5 text-red-500" />}
                      </div>
                      <div className="flex-1">
                        <div className="flex items-center gap-2 mb-1">
                          <span className="font-semibold text-sm">Q{idx + 1}</span>
                          {response.subject && (
                            <span className="text-xs text-muted-foreground bg-primary/10 text-primary px-2 py-0.5 rounded font-medium">
                              {response.subject}
                            </span>
                          )}
                          {response.topic && (
                            <span className="text-xs text-muted-foreground bg-secondary px-2 py-0.5 rounded">
                              {response.topic}
                            </span>
                          )}
                          {isUnanswered && (
                            <span className="text-xs text-amber-600 bg-amber-50 px-2 py-0.5 rounded border border-amber-200">
                              Unanswered
                            </span>
                          )}
                          <span className="text-xs text-muted-foreground ml-auto">{response.time_taken_seconds}s</span>
                        </div>
                        {response.actual_question && (
                          <p className="text-sm text-foreground/90 leading-relaxed">{response.actual_question}</p>
                        )}
                      </div>
                    </div>

                    {!response.is_correct && response.options?.length > 0 && (
                      <div className="ml-8 space-y-1.5">
                        {response.options.map((opt: string, oi: number) => {
                          const optNum = oi + 1;
                          const isCorrect = optNum === response.correct_answer;
                          const isSelected = optNum === response.selected_option;
                          return (
                            <div
                              key={oi}
                              className={`flex items-center gap-2 px-3 py-2 rounded-md text-sm ${
                                isCorrect
                                  ? "bg-green-50 dark:bg-green-950/30 border border-green-200 dark:border-green-800"
                                  : isSelected
                                  ? "bg-red-50 dark:bg-red-950/30 border border-red-200 dark:border-red-800"
                                  : "bg-muted/30"
                              }`}
                            >
                              <span className={`font-bold w-5 flex-shrink-0 ${isCorrect ? "text-green-600" : isSelected ? "text-red-500" : "text-muted-foreground"}`}>
                                {optNum}.
                              </span>
                              <span className={isCorrect ? "text-green-800 dark:text-green-300" : isSelected ? "text-red-800 dark:text-red-300 line-through opacity-70" : "text-muted-foreground"}>
                                {opt}
                              </span>
                              {isCorrect && <CheckCircle2 className="h-3.5 w-3.5 text-green-600 ml-auto flex-shrink-0" />}
                              {isSelected && !isCorrect && <XCircle className="h-3.5 w-3.5 text-red-500 ml-auto flex-shrink-0" />}
                            </div>
                          );
                        })}
                      </div>
                    )}

                    {!response.is_correct && response.actual_question && (
                      <div className="ml-8">
                        <button
                          onClick={() => toggleExplanation(response.question_id)}
                          className="w-full flex items-center gap-2 px-4 py-2.5 rounded-lg border border-amber-200 dark:border-amber-800 bg-amber-50 dark:bg-amber-950/20 hover:bg-amber-100 dark:hover:bg-amber-950/40 transition-colors text-left"
                        >
                          <Lightbulb className="h-4 w-4 text-amber-600 dark:text-amber-400 flex-shrink-0" />
                          <span className="text-sm font-semibold text-amber-700 dark:text-amber-400 flex-1">
                            AI Step-by-Step Solution
                          </span>
                          {explanationStatus === "loading" || explanationStatus === undefined ? (
                            <div className="h-4 w-4 rounded-full border-2 border-amber-400 border-t-transparent animate-spin flex-shrink-0" />
                          ) : isExpanded ? (
                            <ChevronDown className="h-4 w-4 text-amber-600 flex-shrink-0" />
                          ) : (
                            <ChevronRight className="h-4 w-4 text-amber-600 flex-shrink-0" />
                          )}
                        </button>
                        {isExpanded && (
                          <div className="mt-1 px-4 py-3 rounded-b-lg border border-t-0 border-amber-200 dark:border-amber-800 bg-amber-50/50 dark:bg-amber-950/10">
                            {explanationStatus === "loading" || explanationStatus === undefined ? (
                              <div className="space-y-2">
                                <Skeleton className="h-3.5 w-full" />
                                <Skeleton className="h-3.5 w-5/6" />
                                <Skeleton className="h-3.5 w-full" />
                                <Skeleton className="h-3.5 w-4/5" />
                                <Skeleton className="h-3.5 w-3/4" />
                              </div>
                            ) : (
                              <p className="text-sm text-foreground/80 leading-relaxed whitespace-pre-line">
                                {explanationStatus}
                              </p>
                            )}
                          </div>
                        )}
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          </CardContent>
        </Card>

        <div className="flex justify-center gap-4 pb-8">
          <Link href="/tests">
            <Button size="lg">Take Another Test</Button>
          </Link>
          <Link href="/analytics">
            <Button size="lg" variant="outline">View Analytics</Button>
          </Link>
        </div>
      </div>
    </AppLayout>
  );
}
