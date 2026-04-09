import { Link } from "wouter";
import { Button } from "@/components/ui/button";
import { useState, useEffect, useRef } from "react";

const JOURNEY = [
  { day: "Day 1", label: "Signs up free", score: 0, badge: "FREE", color: "bg-gray-400" },
  { day: "Day 2", label: "First mock — 38%", score: 38, badge: "TEST 1", color: "bg-red-400" },
  { day: "Day 3", label: "Second mock — 42%", score: 42, badge: "TEST 2", color: "bg-orange-400" },
  { day: "Day 4", label: "Upgrades to Pro", score: 42, badge: "PRO", color: "bg-blue-500" },
  { day: "Day 5–10", label: "Topic drills — 57%", score: 57, badge: "DRILLS", color: "bg-purple-400" },
  { day: "Day 11–20", label: "Custom tests — 68%", score: 68, badge: "CUSTOM", color: "bg-emerald-400" },
  { day: "Day 21–28", label: "Full mocks — 81%", score: 81, badge: "MOCKS", color: "bg-blue-400" },
  { day: "Day 30", label: "Exam ready — 86%", score: 86, badge: "READY", color: "bg-green-500" },
];

const CHART_DATA = [
  { day: 1, score: 0 }, { day: 2, score: 38 }, { day: 3, score: 42 },
  { day: 5, score: 48 }, { day: 7, score: 53 }, { day: 10, score: 57 },
  { day: 13, score: 62 }, { day: 16, score: 68 }, { day: 20, score: 72 },
  { day: 23, score: 75 }, { day: 25, score: 78 }, { day: 27, score: 81 },
  { day: 30, score: 86 },
];

function ProgressChart() {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const dpr = window.devicePixelRatio || 1;
    const w = canvas.clientWidth;
    const h = canvas.clientHeight;
    canvas.width = w * dpr;
    canvas.height = h * dpr;
    ctx.scale(dpr, dpr);

    const pad = { top: 12, right: 10, bottom: 20, left: 28 };
    const cw = w - pad.left - pad.right;
    const ch = h - pad.top - pad.bottom;

    ctx.clearRect(0, 0, w, h);

    ctx.strokeStyle = "#e5e7eb";
    ctx.lineWidth = 0.5;
    for (let i = 0; i <= 4; i++) {
      const y = pad.top + (ch / 4) * i;
      ctx.beginPath();
      ctx.moveTo(pad.left, y);
      ctx.lineTo(w - pad.right, y);
      ctx.stroke();
    }

    ctx.fillStyle = "#9ca3af";
    ctx.font = "9px system-ui, sans-serif";
    ctx.textAlign = "right";
    [100, 50, 0].forEach((val) => {
      const y = pad.top + ch - (val / 100) * ch;
      ctx.fillText(`${val}`, pad.left - 4, y + 3);
    });

    ctx.textAlign = "center";
    [1, 15, 30].forEach((d) => {
      const x = pad.left + ((d - 1) / 29) * cw;
      ctx.fillText(`${d}`, x, h - 4);
    });

    const points = CHART_DATA.map((p) => ({
      x: pad.left + ((p.day - 1) / 29) * cw,
      y: pad.top + ch - (p.score / 100) * ch,
    }));

    const grad = ctx.createLinearGradient(0, pad.top, 0, pad.top + ch);
    grad.addColorStop(0, "rgba(59, 130, 246, 0.18)");
    grad.addColorStop(1, "rgba(59, 130, 246, 0.02)");
    ctx.beginPath();
    ctx.moveTo(points[0].x, pad.top + ch);
    points.forEach((p) => ctx.lineTo(p.x, p.y));
    ctx.lineTo(points[points.length - 1].x, pad.top + ch);
    ctx.closePath();
    ctx.fillStyle = grad;
    ctx.fill();

    ctx.beginPath();
    ctx.moveTo(points[0].x, points[0].y);
    for (let i = 1; i < points.length; i++) {
      const prev = points[i - 1];
      const curr = points[i];
      const cpx = (prev.x + curr.x) / 2;
      ctx.bezierCurveTo(cpx, prev.y, cpx, curr.y, curr.x, curr.y);
    }
    ctx.strokeStyle = "#3b82f6";
    ctx.lineWidth = 2;
    ctx.stroke();

    const last = points[points.length - 1];
    ctx.beginPath();
    ctx.arc(last.x, last.y, 4, 0, Math.PI * 2);
    ctx.fillStyle = "#3b82f6";
    ctx.fill();
    ctx.beginPath();
    ctx.arc(last.x, last.y, 2, 0, Math.PI * 2);
    ctx.fillStyle = "#fff";
    ctx.fill();

    const first = points[1];
    ctx.beginPath();
    ctx.arc(first.x, first.y, 3, 0, Math.PI * 2);
    ctx.fillStyle = "#ef4444";
    ctx.fill();
  }, []);

  return <canvas ref={canvasRef} className="w-full h-full" style={{ display: "block" }} />;
}

export default function LandingPage() {
  const [active, setActive] = useState(0);

  useEffect(() => {
    const t = setInterval(() => setActive((p) => (p + 1) % JOURNEY.length), 3000);
    return () => clearInterval(t);
  }, []);

  const step = JOURNEY[active];

  return (
    <div className="min-h-[100dvh] flex flex-col bg-background">
      <header className="h-14 flex items-center px-4 sm:px-6 border-b border-border/40 bg-card shrink-0">
        <div className="font-bold text-base sm:text-lg tracking-tight text-primary">EAMCET Prep Portal</div>
        <div className="ml-auto flex gap-2 sm:gap-3 items-center">
          <Link href="/sign-in" className="text-sm font-medium text-muted-foreground hover:text-foreground cursor-pointer">
            Sign In
          </Link>
          <Link href="/sign-up">
            <Button size="sm">Get Started</Button>
          </Link>
        </div>
      </header>

      <main className="flex-1 flex flex-col lg:flex-row">
        <div className="flex-1 flex flex-col justify-center px-5 sm:px-10 lg:px-16 py-8 lg:py-0 lg:max-w-[480px] xl:max-w-[520px]">
          <div className="space-y-5">
            <div className="inline-flex items-center rounded-full border border-primary/20 bg-primary/5 px-3 py-1 text-xs font-medium text-primary">
              2 free tests — no card needed
            </div>

            <h1 className="text-3xl sm:text-4xl font-bold tracking-tight text-foreground leading-tight">
              From <span className="text-red-500">38%</span> to <span className="text-green-600">86%</span> in 30 days.
            </h1>

            <p className="text-base text-muted-foreground leading-relaxed">
              Take mock tests, find your weak spots, drill them with AI-powered explanations, and watch your score climb — just like Ravi did.
            </p>

            <div className="flex gap-3 pt-1">
              <Link href="/sign-up">
                <Button size="lg" className="h-12 px-6 text-sm">Start Free</Button>
              </Link>
              <Link href="/pricing">
                <Button variant="outline" size="lg" className="h-12 px-6 text-sm bg-card">See Plans</Button>
              </Link>
            </div>

            <div className="flex gap-6 pt-3 text-center">
              {[
                { val: "419", label: "Questions" },
                { val: "3", label: "Subjects" },
                { val: "2", label: "Test Modes" },
              ].map((s) => (
                <div key={s.label}>
                  <div className="text-xl font-bold text-primary">{s.val}</div>
                  <div className="text-[11px] text-muted-foreground">{s.label}</div>
                </div>
              ))}
            </div>
          </div>
        </div>

        <div className="flex-1 flex flex-col bg-muted/20 lg:border-l border-t lg:border-t-0 border-border/40">
          <div className="flex-1 flex flex-col px-4 sm:px-8 py-5 gap-4">
            <div className="flex items-center justify-between shrink-0">
              <h2 className="text-sm font-semibold text-foreground">Ravi's 30-Day Journey</h2>
              <div className="flex items-center gap-2">
                <span className="text-lg font-bold text-red-500">38%</span>
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" className="w-4 h-4 text-muted-foreground">
                  <path d="M5 12h14" /><path d="M12 5l7 7-7 7" />
                </svg>
                <span className="text-lg font-bold text-green-600">86%</span>
              </div>
            </div>

            <div className="flex-1 flex flex-col lg:flex-row gap-4 min-h-0">
              <div className="flex-1 min-h-0 overflow-y-auto pr-1">
                <div className="space-y-0.5">
                  {JOURNEY.map((s, i) => (
                    <div
                      key={i}
                      onClick={() => setActive(i)}
                      className={`flex items-center gap-3 px-3 py-2 rounded-lg cursor-pointer transition-all duration-150 select-none active:scale-[0.98] ${
                        active === i
                          ? "bg-card shadow-sm border border-border/60"
                          : "hover:bg-card/50"
                      }`}
                    >
                      <div className={`w-2 h-2 rounded-full shrink-0 ${s.color}`} />
                      <div className="flex-1 min-w-0">
                        <div className="flex items-center gap-2">
                          <span className="text-[10px] font-mono text-muted-foreground">{s.day}</span>
                          <span className={`text-[9px] font-semibold px-1.5 py-0.5 rounded ${
                            s.badge === "PRO" ? "bg-blue-100 text-blue-700" :
                            s.badge === "READY" ? "bg-green-100 text-green-700" :
                            "bg-muted text-muted-foreground"
                          }`}>
                            {s.badge}
                          </span>
                        </div>
                        <p className={`text-sm truncate transition-colors ${
                          active === i ? "text-foreground font-medium" : "text-muted-foreground"
                        }`}>
                          {s.label}
                        </p>
                      </div>
                      {s.score > 0 && (
                        <span className={`text-xs font-bold tabular-nums ${
                          s.score >= 80 ? "text-green-600" :
                          s.score >= 60 ? "text-blue-600" :
                          s.score >= 45 ? "text-orange-500" :
                          "text-red-500"
                        }`}>
                          {s.score}%
                        </span>
                      )}
                    </div>
                  ))}
                </div>
              </div>

              <div className="lg:w-[260px] xl:w-[300px] flex flex-col gap-3 shrink-0">
                <div className="rounded-xl border bg-card p-3 shadow-sm flex-1 min-h-0">
                  <div className="text-xs font-semibold text-muted-foreground mb-1">Score over 30 days</div>
                  <div className="h-[120px]">
                    <ProgressChart />
                  </div>
                </div>

                <div className="rounded-xl border bg-card p-3 shadow-sm">
                  <div className="text-xs font-semibold text-muted-foreground mb-2">Day 30 — Subject Accuracy</div>
                  <div className="space-y-2">
                    {[
                      { name: "Math", pct: 91, color: "bg-blue-500" },
                      { name: "Physics", pct: 84, color: "bg-purple-500" },
                      { name: "Chemistry", pct: 82, color: "bg-emerald-500" },
                    ].map((s) => (
                      <div key={s.name} className="flex items-center gap-2">
                        <span className="text-xs text-muted-foreground w-16 shrink-0">{s.name}</span>
                        <div className="flex-1 h-1.5 rounded-full bg-muted overflow-hidden">
                          <div className={`h-full rounded-full ${s.color}`} style={{ width: `${s.pct}%` }} />
                        </div>
                        <span className="text-xs font-mono text-foreground w-8 text-right">{s.pct}%</span>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="rounded-xl border bg-card p-3 shadow-sm">
                  <div className="text-xs font-semibold text-muted-foreground mb-2">Avg. Speed per Question</div>
                  <div className="flex items-end justify-between px-2">
                    {[
                      { label: "Day 1", val: 48, h: "100%", color: "bg-red-300" },
                      { label: "Day 15", val: 35, h: "73%", color: "bg-amber-300" },
                      { label: "Day 30", val: 28, h: "58%", color: "bg-green-400" },
                    ].map((b) => (
                      <div key={b.label} className="text-center">
                        <div className="h-10 flex items-end justify-center">
                          <div className={`w-6 rounded-t ${b.color}`} style={{ height: b.h }} />
                        </div>
                        <div className="text-[10px] font-bold text-foreground mt-1">{b.val}s</div>
                        <div className="text-[9px] text-muted-foreground">{b.label}</div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>

            <div className="shrink-0 flex items-center justify-between text-xs text-muted-foreground border-t border-border/40 pt-3">
              <span>
                Now showing: <strong className="text-foreground">{step.day}</strong> — {step.label}
              </span>
              <div className="flex gap-1">
                {JOURNEY.map((_, i) => (
                  <button
                    key={i}
                    onClick={() => setActive(i)}
                    className={`w-1.5 h-1.5 rounded-full transition-all duration-150 cursor-pointer active:scale-150 ${
                      active === i ? "bg-primary" : "bg-border hover:bg-muted-foreground"
                    }`}
                  />
                ))}
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
