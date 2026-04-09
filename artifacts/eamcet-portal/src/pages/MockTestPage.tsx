import { useState, useEffect, useRef, useCallback } from "react";
import { useLocation, useSearch } from "wouter";
import { useAuth } from "@/contexts/AuthContext";
import { useQuery } from "@tanstack/react-query";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { AlertCircle, ArrowLeft, Timer, ChevronLeft, ChevronRight } from "lucide-react";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { CreditCard } from "lucide-react";

type QuestionResponse = {
  question_id: string;
  selected_option: number;
  is_correct: boolean;
  time_taken_seconds: number;
};

import { API_BASE } from "@/lib/utils";

const SECONDS_PER_QUESTION = 68;

function getTestConfig(searchString: string) {
  const params = new URLSearchParams(searchString);
  const mode = params.get("mode") || "mock";
  const subject = params.get("subject") || "";
  const topic = params.get("topic") || "";
  const customSubjects = params.get("subjects")?.split(",").filter(Boolean) || [];
  const customTopics = params.get("topics")?.split(",").filter(Boolean) || [];
  const customDifficulties = params.get("difficulties")?.split(",").filter(Boolean) || [];
  const customCount = Math.min(75, Math.max(1, parseInt(params.get("count") || "10", 10)));
  return { mode, subject, topic, customSubjects, customTopics, customDifficulties, customCount };
}

function modeLabel(mode: string, subject: string, topic: string) {
  switch (mode) {
    case "subject": return `${subject} Practice`;
    case "topic": return `${topic} Drill`;
    case "custom": return "Custom Test";
    default: return "Mock Test";
  }
}

function formatTime(totalSeconds: number): string {
  const h = Math.floor(totalSeconds / 3600);
  const m = Math.floor((totalSeconds % 3600) / 60);
  const s = totalSeconds % 60;
  if (h > 0) return `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  return `${m}:${String(s).padStart(2, "0")}`;
}

interface CustomConfig {
  subjects: string[];
  topics: string[];
  difficulties: string[];
  count: number;
}

async function fetchQuestions(
  mode: string,
  subject: string,
  topic: string,
  authHeaders: Record<string, string>,
  custom?: CustomConfig
) {
  let url: string;
  switch (mode) {
    case "subject":
      url = `${API_BASE}/questions/subject/${encodeURIComponent(subject)}?count=10&t=${Date.now()}`;
      break;
    case "topic":
      url = `${API_BASE}/questions/topic/${encodeURIComponent(topic)}?count=5&t=${Date.now()}`;
      break;
    case "custom": {
      const body: any = { count: custom?.count || 10 };
      if (custom?.subjects && custom.subjects.length > 0) body.subjects = custom.subjects;
      if (custom?.topics && custom.topics.length > 0) body.topics = custom.topics;
      if (custom?.difficulties && custom.difficulties.length > 0) body.difficulties = custom.difficulties;
      const res = await fetch(`${API_BASE}/questions/custom`, {
        method: "POST",
        headers: { "Content-Type": "application/json", ...authHeaders },
        body: JSON.stringify(body),
      });
      if (res.status === 403) {
        const err = await res.json();
        throw new Error(err.message || "Plan upgrade required");
      }
      if (!res.ok) throw new Error("Failed to fetch questions");
      return res.json();
    }
    default:
      url = `${API_BASE}/questions/mock?t=${Date.now()}`;
  }
  const res = await fetch(url, { headers: authHeaders });
  if (res.status === 403) {
    const err = await res.json();
    throw new Error(err.message || "Plan upgrade required");
  }
  if (!res.ok) throw new Error("Failed to fetch questions");
  return res.json();
}

function getSubjectSections(questions: any[]): { subject: string; startIdx: number; count: number }[] {
  const sections: { subject: string; startIdx: number; count: number }[] = [];
  let currentSubject = "";
  for (let i = 0; i < questions.length; i++) {
    const subj = questions[i].subject ?? "Unknown";
    if (subj !== currentSubject) {
      sections.push({ subject: subj, startIdx: i, count: 1 });
      currentSubject = subj;
    } else {
      sections[sections.length - 1].count++;
    }
  }
  return sections;
}

export default function MockTestPage() {
  const { user, getAuthHeaders } = useAuth();
  const [, setLocation] = useLocation();
  const searchString = useSearch();

  const { mode, subject, topic, customSubjects, customTopics, customDifficulties, customCount } = getTestConfig(searchString);
  const draftKey = mode === "subject" ? subject : mode === "topic" ? topic : "mixed";

  const authHeaders = getAuthHeaders();
  const customConfig: CustomConfig = { subjects: customSubjects, topics: customTopics, difficulties: customDifficulties, count: customCount };
  const { data: questions, isLoading, isError, error: queryError } = useQuery({
    queryKey: ["test-questions", mode, subject, topic, searchString],
    queryFn: () => fetchQuestions(mode, subject, topic, authHeaders, customConfig),
    staleTime: 0,
    gcTime: 0,
  });

  const [currentIndex, setCurrentIndex] = useState(0);
  const [responses, setResponses] = useState<Record<number, QuestionResponse>>({});
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [draftRestored, setDraftRestored] = useState(false);
  const [creditUsed, setCreditUsed] = useState(false);
  const [showNavigator, setShowNavigator] = useState(false);

  const [remainingTime, setRemainingTime] = useState(0);
  const timerStartedRef = useRef(false);
  const questionStartTimeRef = useRef<number>(Date.now());
  const autoSubmitTriggeredRef = useRef(false);

  useEffect(() => {
    if (!questions || questions.length === 0 || timerStartedRef.current) return;
    timerStartedRef.current = true;
    setRemainingTime(questions.length * SECONDS_PER_QUESTION);
  }, [questions]);

  useEffect(() => {
    if (remainingTime <= 0 || isSubmitting) return;
    const interval = setInterval(() => {
      setRemainingTime(prev => {
        if (prev <= 1) {
          clearInterval(interval);
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
    return () => clearInterval(interval);
  }, [remainingTime > 0, isSubmitting]);

  useEffect(() => {
    if (remainingTime === 0 && timerStartedRef.current && !isSubmitting && !autoSubmitTriggeredRef.current && questions && questions.length > 0) {
      autoSubmitTriggeredRef.current = true;
      handleSubmitTest();
    }
  }, [remainingTime]);

  const saveDraft = useCallback(async (
    currentResponses: Record<number, QuestionResponse>,
    idx: number,
    timeLeft: number
  ) => {
    if (!user || !questions) return;
    try {
      await fetch(`${API_BASE}/sessions/draft`, {
        method: "PUT",
        headers: { "Content-Type": "application/json", ...getAuthHeaders() },
        body: JSON.stringify({
          subject: draftKey,
          questions,
          answers: Object.values(currentResponses),
          current_index: idx,
          time_elapsed: timeLeft,
        }),
      });
    } catch {}
  }, [user, questions, getAuthHeaders, draftKey]);

  const deleteDraft = useCallback(async () => {
    if (!user) return;
    try {
      await fetch(`${API_BASE}/sessions/draft/${draftKey}`, {
        method: "DELETE",
        headers: getAuthHeaders(),
      });
    } catch {}
  }, [user, getAuthHeaders, draftKey]);

  useEffect(() => {
    if (!questions || questions.length === 0 || !user || creditUsed) return;
    async function consumeCredit() {
      try {
        let res = await fetch(`${API_BASE}/credits/use`, {
          method: "POST",
          headers: { "Content-Type": "application/json", ...getAuthHeaders() },
        });
        if (res.status === 403) {
          const body = await res.json();
          if (body.error === "no_credits") {
            await fetch(`${API_BASE}/credits/init`, {
              method: "POST",
              headers: { "Content-Type": "application/json", ...getAuthHeaders() },
            });
            res = await fetch(`${API_BASE}/credits/use`, {
              method: "POST",
              headers: { "Content-Type": "application/json", ...getAuthHeaders() },
            });
          }
        }
        if (res.ok) {
          setCreditUsed(true);
        }
      } catch {}
    }
    consumeCredit();
  }, [questions, user, creditUsed, getAuthHeaders]);

  useEffect(() => {
    if (!questions || !user || draftRestored) return;
    async function tryRestoreDraft() {
      try {
        const res = await fetch(`${API_BASE}/sessions/draft/${draftKey}`, {
          headers: getAuthHeaders(),
        });
        if (res.ok) {
          const draft = await res.json();
          if (draft && Array.isArray(draft.answers) && draft.answers.length > 0) {
            const restoredResponses: Record<number, QuestionResponse> = {};
            for (const ans of draft.answers) {
              const idx = questions.findIndex((q: any) => q.question_id === ans.question_id);
              if (idx >= 0) restoredResponses[idx] = ans;
            }
            setResponses(restoredResponses);
            const unanswered = questions.findIndex((_: any, i: number) => !restoredResponses[i]);
            setCurrentIndex(unanswered >= 0 ? unanswered : questions.length - 1);
            if (draft.time_elapsed && draft.time_elapsed > 0) {
              setRemainingTime(draft.time_elapsed);
            }
          }
        }
      } catch {}
      setDraftRestored(true);
    }
    tryRestoreDraft();
  }, [questions, user, draftRestored, getAuthHeaders, draftKey]);

  useEffect(() => {
    questionStartTimeRef.current = Date.now();
  }, [currentIndex]);

  const handleSubmitTest = async () => {
    if (isSubmitting || !questions) return;
    setIsSubmitting(true);
    await deleteDraft();

    const allResponses: QuestionResponse[] = [];
    for (let i = 0; i < questions.length; i++) {
      if (responses[i]) {
        allResponses.push(responses[i]);
      } else {
        allResponses.push({
          question_id: questions[i].question_id,
          selected_option: 0,
          is_correct: false,
          time_taken_seconds: 0,
        });
      }
    }

    const totalScore = allResponses.filter(r => r.is_correct).length;
    const totalTime = allResponses.reduce((acc, curr) => acc + curr.time_taken_seconds, 0);
    const sessionId = "SESSION_" + Date.now();

    try {
      const res = await fetch(`${API_BASE}/sessions`, {
        method: "POST",
        headers: { "Content-Type": "application/json", ...getAuthHeaders() },
        body: JSON.stringify({
          test_session_id: sessionId,
          student_id: user?.id || "anonymous",
          total_score: totalScore,
          total_time_seconds: totalTime,
          responses: allResponses,
        }),
      });
      if (res.ok) {
        setLocation(`/report/${sessionId}`);
      } else {
        setIsSubmitting(false);
        setLocation("/dashboard");
      }
    } catch {
      setIsSubmitting(false);
      setLocation("/dashboard");
    }
  };

  if (isLoading) {
    return (
      <div className="min-h-[100dvh] flex items-center justify-center bg-background p-4">
        <Card className="w-full max-w-3xl">
          <CardHeader><Skeleton className="h-6 w-32" /></CardHeader>
          <CardContent className="space-y-6">
            <Skeleton className="h-24 w-full" />
            <div className="space-y-3">
              {[...Array(4)].map((_, i) => <Skeleton key={i} className="h-12 w-full" />)}
            </div>
          </CardContent>
        </Card>
      </div>
    );
  }

  const isModeRestricted = queryError?.message?.includes("requires a");

  if (isError || !questions || questions.length === 0) {
    return (
      <div className="min-h-[100dvh] flex items-center justify-center bg-background p-4">
        <div className="max-w-md space-y-4">
          <Alert variant="destructive">
            <AlertCircle className="h-4 w-4" />
            <AlertTitle>{isModeRestricted ? "Plan Upgrade Required" : "No Questions Found"}</AlertTitle>
            <AlertDescription>
              {isModeRestricted ? queryError?.message :
               mode === "topic" ? `No questions found for topic "${topic}". Try a different topic.` :
               mode === "subject" ? `No questions found for "${subject}".` :
               "Could not load questions. Please try again later."}
            </AlertDescription>
          </Alert>
          <Button variant="outline" onClick={() => setLocation("/tests")} className="w-full">
            <ArrowLeft className="h-4 w-4 mr-2" /> Back to Test Selection
          </Button>
        </div>
      </div>
    );
  }

  const currentQuestion = questions[currentIndex];
  const progress = (Object.keys(responses).length / questions.length) * 100;
  const answeredCount = Object.keys(responses).length;
  const isCurrentAnswered = !!responses[currentIndex];
  const sections = getSubjectSections(questions);
  const isTimeLow = remainingTime <= 60 && remainingTime > 0;
  const isTimeExpired = remainingTime === 0 && timerStartedRef.current;

  const handleOptionSelect = async (optionIndex: number) => {
    if (isSubmitting) return;
    const wasAlreadyAnswered = isCurrentAnswered;
    const timeTaken = Math.floor((Date.now() - questionStartTimeRef.current) / 1000);
    const selectedOption = optionIndex + 1;
    const isCorrect = selectedOption === currentQuestion.correct_answer;

    const newResponse: QuestionResponse = {
      question_id: currentQuestion.question_id,
      selected_option: selectedOption,
      is_correct: isCorrect,
      time_taken_seconds: timeTaken,
    };

    const newResponses = { ...responses, [currentIndex]: newResponse };
    setResponses(newResponses);

    if (!wasAlreadyAnswered && currentIndex < questions.length - 1) {
      const nextUnanswered = questions.findIndex((_: any, i: number) => i > currentIndex && !newResponses[i]);
      const nextIndex = nextUnanswered >= 0 ? nextUnanswered : currentIndex + 1;
      await saveDraft(newResponses, nextIndex, remainingTime);
      setCurrentIndex(nextIndex);
    } else {
      await saveDraft(newResponses, currentIndex, remainingTime);
    }
  };

  return (
    <div className="min-h-[100dvh] flex flex-col bg-background">
      <header className="h-12 sm:h-14 flex items-center px-3 sm:px-4 md:px-6 border-b border-border/50 bg-card shrink-0">
        <button onClick={() => setLocation("/tests")} className="text-muted-foreground hover:text-foreground mr-2 sm:mr-3 shrink-0">
          <ArrowLeft className="h-4 w-4" />
        </button>
        <div className="font-bold tracking-tight text-xs sm:text-sm truncate">{modeLabel(mode, subject, topic)}</div>
        <div className="ml-auto flex items-center gap-1.5 sm:gap-3 text-sm font-medium shrink-0">
          <div className={`flex items-center gap-1 sm:gap-1.5 font-mono px-1.5 sm:px-2.5 py-1 rounded-md border text-xs sm:text-sm ${isTimeLow ? "bg-red-50 border-red-300 text-red-600 animate-pulse" : isTimeExpired ? "bg-red-100 border-red-400 text-red-700" : "bg-muted/50 border-border/50 text-foreground"}`}>
            <Timer className="h-3 w-3 sm:h-3.5 sm:w-3.5" />
            {formatTime(remainingTime)}
          </div>
          <div className="text-primary font-bold text-xs sm:text-sm">
            {answeredCount}/{questions.length}
          </div>
          <button
            onClick={() => setShowNavigator(!showNavigator)}
            className="px-1.5 sm:px-2 py-1 text-[10px] sm:text-xs rounded border border-border hover:bg-muted transition-colors hidden sm:block"
          >
            {showNavigator ? "Hide" : "Navigator"}
          </button>
        </div>
      </header>

      <div className="h-1 w-full bg-secondary">
        <div className="h-full bg-primary transition-all duration-300 ease-in-out" style={{ width: `${progress}%` }} />
      </div>

      {currentIndex === 0 && !creditUsed && answeredCount === 0 && (
        <div className="flex items-center justify-center gap-2 text-xs text-muted-foreground bg-amber-50 border-b border-amber-200 px-3 py-1.5">
          <CreditCard className="h-3 w-3" />
          <span>This test will use 1 credit from your balance</span>
        </div>
      )}

      <div className="flex-1 flex overflow-hidden">
        <main className="flex-1 flex items-start sm:items-center justify-center p-3 sm:p-6 overflow-y-auto">
          <Card className="w-full max-w-4xl shadow-lg border-border/50">
            <CardHeader className="bg-muted/30 border-b border-border/50 pb-4 sm:pb-6 px-4 sm:px-6">
              <div className="flex flex-wrap gap-1.5 sm:gap-2 mb-2 sm:mb-3">
                <Badge variant="secondary" className="bg-primary/10 text-primary text-[10px] sm:text-xs">
                  {currentQuestion.subject}
                </Badge>
                {currentQuestion.topic && (
                  <Badge variant="outline" className="text-[10px] sm:text-xs">{currentQuestion.topic}</Badge>
                )}
                <Badge variant="outline" className="text-[10px] sm:text-xs">{currentQuestion.difficulty_tag}</Badge>
                <span className="ml-auto text-[10px] sm:text-xs text-muted-foreground font-medium">
                  Q{currentIndex + 1}/{questions.length}
                </span>
              </div>
              <CardTitle className="text-base sm:text-xl md:text-2xl font-medium leading-relaxed">
                {currentQuestion.actual_question}
              </CardTitle>
            </CardHeader>
            <CardContent className="p-3 sm:p-6">
              <div className="space-y-2 sm:space-y-3">
                {currentQuestion.options.map((option: string, idx: number) => {
                  const isSelected = isCurrentAnswered && responses[currentIndex]?.selected_option === idx + 1;
                  return (
                    <button
                      key={`${currentIndex}-${idx}`}
                      onClick={() => handleOptionSelect(idx)}
                      disabled={isSubmitting}
                      className={`w-full text-left p-3 sm:p-4 rounded-lg border transition-all focus:outline-none focus:ring-2 focus:ring-primary focus:ring-offset-2 disabled:opacity-60 ${
                        isSelected
                          ? "border-primary bg-primary/10 ring-2 ring-primary/30"
                          : "border-border bg-card hover:bg-accent hover:border-primary/50"
                      }`}
                    >
                      <div className="flex items-start gap-3 sm:gap-4">
                        <div className={`flex-shrink-0 w-6 h-6 rounded-full border flex items-center justify-center text-xs font-bold mt-0.5 ${
                          isSelected ? "border-primary bg-primary text-primary-foreground" : "border-primary/30 text-primary"
                        }`}>
                          {String.fromCharCode(65 + idx)}
                        </div>
                        <span className="text-sm sm:text-base font-medium">{option}</span>
                      </div>
                    </button>
                  );
                })}
              </div>

              <div className="flex items-center justify-between mt-6 pt-4 border-t border-border/50">
                <Button
                  variant="outline"
                  size="sm"
                  disabled={currentIndex === 0}
                  onClick={() => setCurrentIndex(currentIndex - 1)}
                >
                  <ChevronLeft className="h-4 w-4 mr-1" /> Previous
                </Button>

                {answeredCount === questions.length ? (
                  <Button onClick={handleSubmitTest} disabled={isSubmitting} className="bg-green-600 hover:bg-green-700 text-white">
                    Submit Test
                  </Button>
                ) : currentIndex < questions.length - 1 ? (
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => setCurrentIndex(currentIndex + 1)}
                  >
                    Next <ChevronRight className="h-4 w-4 ml-1" />
                  </Button>
                ) : (
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={handleSubmitTest}
                    disabled={isSubmitting}
                    className="text-amber-600 border-amber-300 hover:bg-amber-50"
                  >
                    Submit ({questions.length - answeredCount} unanswered)
                  </Button>
                )}
              </div>
            </CardContent>
          </Card>
        </main>

        {showNavigator && (
          <aside className="w-64 border-l border-border/50 bg-card p-4 overflow-y-auto shrink-0 hidden sm:block">
            <div className="text-sm font-semibold mb-3">Question Navigator</div>
            {sections.map((section) => (
              <div key={`${section.subject}-${section.startIdx}`} className="mb-4">
                <div className="text-xs font-medium text-muted-foreground mb-2 uppercase tracking-wide">
                  {section.subject}
                </div>
                <div className="grid grid-cols-5 gap-1.5">
                  {Array.from({ length: section.count }, (_, i) => {
                    const qIdx = section.startIdx + i;
                    const isAnswered = !!responses[qIdx];
                    const isCurrent = qIdx === currentIndex;
                    return (
                      <button
                        key={qIdx}
                        onClick={() => setCurrentIndex(qIdx)}
                        className={`w-8 h-8 rounded text-xs font-medium transition-all ${
                          isCurrent
                            ? "bg-primary text-primary-foreground ring-2 ring-primary/50"
                            : isAnswered
                            ? "bg-green-100 text-green-700 border border-green-300"
                            : "bg-muted/50 text-muted-foreground border border-border hover:bg-muted"
                        }`}
                      >
                        {qIdx + 1}
                      </button>
                    );
                  })}
                </div>
              </div>
            ))}
            <div className="mt-4 space-y-1 text-xs text-muted-foreground">
              <div className="flex items-center gap-2">
                <div className="w-3 h-3 rounded bg-green-100 border border-green-300" /> Answered
              </div>
              <div className="flex items-center gap-2">
                <div className="w-3 h-3 rounded bg-muted/50 border border-border" /> Unanswered
              </div>
              <div className="flex items-center gap-2">
                <div className="w-3 h-3 rounded bg-primary" /> Current
              </div>
            </div>
          </aside>
        )}
      </div>

      {isSubmitting && (
        <div className="fixed inset-0 bg-background/80 backdrop-blur-sm flex items-center justify-center z-50">
          <div className="flex flex-col items-center gap-4 p-6 bg-card rounded-xl shadow-xl border border-border">
            <div className="h-8 w-8 rounded-full border-4 border-primary border-t-transparent animate-spin" />
            <div className="text-lg font-medium">
              {isTimeExpired ? "Time's up! Submitting your test..." : "Submitting your test..."}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
