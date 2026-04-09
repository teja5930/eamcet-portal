import AppLayout from "@/components/AppLayout";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Target, Clock, TrendingUp, TrendingDown, BarChart3, BookOpen, Layers, Milestone, Brain, Gauge } from "lucide-react";

const sections = [
  {
    title: "Accuracy",
    icon: Target,
    color: "text-blue-600 bg-blue-100 dark:bg-blue-900/30",
    what: "The percentage of questions you answered correctly.",
    how: "We look at how many questions you got right out of the total number of questions in the test.",
    example: "You answered 12 out of 15 correctly — your accuracy is 80%.",
  },
  {
    title: "Speed",
    icon: Clock,
    color: "text-orange-600 bg-orange-100 dark:bg-orange-900/30",
    what: "How fast you answer each question on average.",
    how: "We take the total time you spent on the test and spread it evenly across all the questions to get your average pace.",
    example: "You finished 15 questions in about 7 and a half minutes — that's roughly 30 seconds per question.",
  },
  {
    title: "Subject Breakdown",
    icon: Layers,
    color: "text-violet-600 bg-violet-100 dark:bg-violet-900/30",
    what: "How you perform in each subject — Mathematics, Physics, and Chemistry.",
    how: "We group all the questions you've ever attempted by subject and check how many you got right in each one.",
    example: "Out of 50 Math questions across all your tests, you got 35 right — so your Math accuracy is 70%.",
  },
  {
    title: "Topic Performance",
    icon: BookOpen,
    color: "text-green-600 bg-green-100 dark:bg-green-900/30",
    what: "Your accuracy in each individual topic like Kinematics, Organic Chemistry, or Probability.",
    how: "We collect every question you've answered in a specific topic across all your tests and see how many you got right overall.",
    example: "You've seen 8 Kinematics questions so far and got 3 right — your Kinematics accuracy is about 38%.",
  },
  {
    title: "Strong Topics",
    icon: TrendingUp,
    color: "text-emerald-600 bg-emerald-100 dark:bg-emerald-900/30",
    what: "Topics where you consistently perform well.",
    how: "If you're getting 3 out of every 4 questions right (or better) in a topic across all your tests, we mark it as a strong area.",
    example: "You've been scoring above 80% in Probability — it shows up as one of your strengths.",
  },
  {
    title: "Weak Topics",
    icon: TrendingDown,
    color: "text-red-600 bg-red-100 dark:bg-red-900/30",
    what: "Topics where you need more practice.",
    how: "If you're getting fewer than half the questions right in a topic across all your tests, we flag it as an area to focus on.",
    example: "You've only been getting about 35% in Thermodynamics — it shows up as a focus area for you.",
  },
  {
    title: "Score Trend",
    icon: BarChart3,
    color: "text-indigo-600 bg-indigo-100 dark:bg-indigo-900/30",
    what: "How your test scores have changed over time.",
    how: "We line up all your tests in the order you took them and show how your scores went up, down, or stayed flat.",
    example: "Your first test was 40%, then 52%, then 61% — you're clearly on an upward trend.",
  },
  {
    title: "Improvement",
    icon: Gauge,
    color: "text-cyan-600 bg-cyan-100 dark:bg-cyan-900/30",
    what: "How much you improved or declined compared to your previous test.",
    how: "We look at your most recent test and compare it to the one right before it — both for accuracy and speed.",
    example: "Your last test was 65% and the one before was 58% — that's a 7% improvement.",
  },
  {
    title: "Journey (Pro)",
    icon: Milestone,
    color: "text-amber-600 bg-amber-100 dark:bg-amber-900/30",
    what: "Your full progress timeline from your very first test to today.",
    how: "We show every test you've taken as a bar chart so you can see the big picture, plus how each subject improved from where you started to where you are now.",
    example: "Your Math started at 45% on day one and is now at 72% — a 27% climb over your entire prep journey.",
  },
  {
    title: "Subject Improvement",
    icon: Brain,
    color: "text-pink-600 bg-pink-100 dark:bg-pink-900/30",
    what: "Whether you're getting better or worse in each subject.",
    how: "We compare how you did in each subject in your latest test versus the test before it to see which way you're heading.",
    example: "Physics was 60% in your last test and 55% the time before — you're up 5% and heading in the right direction.",
  },
];

export default function HowAnalyticsPage() {
  return (
    <AppLayout>
      <div className="max-w-4xl mx-auto p-6 md:p-10 space-y-8">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">How We Track Your Progress</h1>
          <p className="text-muted-foreground mt-2">
            Here's exactly how every metric on your dashboard, analytics, and report pages is calculated. No black boxes — everything is transparent.
          </p>
        </div>

        <div className="space-y-4">
          {sections.map((s) => (
            <Card key={s.title}>
              <CardHeader className="pb-3">
                <CardTitle className="flex items-center gap-3 text-lg">
                  <div className={`p-2 rounded-lg ${s.color}`}>
                    <s.icon className="h-5 w-5" />
                  </div>
                  {s.title}
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-3">
                <div>
                  <div className="text-xs font-semibold uppercase tracking-wide text-muted-foreground mb-1">What it shows</div>
                  <p className="text-sm">{s.what}</p>
                </div>
                <div>
                  <div className="text-xs font-semibold uppercase tracking-wide text-muted-foreground mb-1">How it's calculated</div>
                  <p className="text-sm">{s.how}</p>
                </div>
                <div className="bg-muted/50 rounded-lg p-3 border border-border/50">
                  <div className="text-xs font-semibold uppercase tracking-wide text-muted-foreground mb-1">Example</div>
                  <p className="text-sm text-muted-foreground">{s.example}</p>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </AppLayout>
  );
}
