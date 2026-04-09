import { useState, useEffect } from "react";
import { useLocation } from "wouter";
import { useAuth } from "@/contexts/AuthContext";
import AppLayout from "@/components/AppLayout";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Check, X, Zap, Crown, Sparkles, ArrowLeft, Loader2, AlertCircle } from "lucide-react";

import { API_BASE } from "@/lib/utils";

declare global {
  interface Window {
    Razorpay: any;
  }
}

interface Plan {
  key: string;
  name: string;
  price: string;
  priceValue: number;
  period: string;
  description: string;
  features: string[];
  icon: React.ReactNode;
  highlight: boolean;
  buttonText: string;
}

const plans: Plan[] = [
  {
    key: "free",
    name: "Free",
    price: "₹0",
    priceValue: 0,
    period: "forever",
    description: "Taste the full experience",
    features: [
      "2 mock tests (one-time)",
      "Full exam simulation",
      "Performance analytics",
      "Test history",
    ],
    icon: <Zap className="h-6 w-6 text-blue-500" />,
    highlight: false,
    buttonText: "Current Plan",
  },
  {
    key: "practice",
    name: "Practice",
    price: "₹49",
    priceValue: 49,
    period: "one-time",
    description: "More tests with custom practice",
    features: [
      "5 additional test credits",
      "Mock + Custom tests",
      "AI explanations for wrong answers",
      "Test reports after each test",
      "No analytics or history",
    ],
    icon: <Sparkles className="h-6 w-6 text-purple-500" />,
    highlight: false,
    buttonText: "Get Practice",
  },
  {
    key: "pro",
    name: "Pro",
    price: "₹299",
    priceValue: 299,
    period: "/month",
    description: "Complete preparation toolkit",
    features: [
      "30 test credits per month",
      "Mock + Custom tests",
      "Full performance analytics",
      "Test history & score trends",
      "AI explanations for wrong answers",
      "Your Journey dashboard",
    ],
    icon: <Crown className="h-6 w-6 text-amber-500" />,
    highlight: true,
    buttonText: "Go Pro",
  },
];

export default function PricingPage() {
  const { user, getAuthHeaders } = useAuth();
  const [, setLocation] = useLocation();
  const [credits, setCredits] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [processingPlan, setProcessingPlan] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  useEffect(() => {
    async function loadCredits() {
      try {
        const res = await fetch(`${API_BASE}/credits`, { headers: getAuthHeaders() });
        if (res.ok) setCredits(await res.json());
      } catch {}
      setLoading(false);
    }
    loadCredits();
  }, [getAuthHeaders]);

  useEffect(() => {
    const script = document.createElement("script");
    script.src = "https://checkout.razorpay.com/v1/checkout.js";
    script.async = true;
    document.body.appendChild(script);
    return () => {
      document.body.removeChild(script);
    };
  }, []);

  const currentPlan = credits?.plan_type ?? "free";

  async function handleUpgrade(planKey: string) {
    if (planKey === "free" || planKey === currentPlan) return;
    setError(null);
    setSuccess(null);
    setProcessingPlan(planKey);

    try {
      const orderRes = await fetch(`${API_BASE}/payments/create-order`, {
        method: "POST",
        headers: { "Content-Type": "application/json", ...getAuthHeaders() },
        body: JSON.stringify({ plan_type: planKey }),
      });

      if (!orderRes.ok) {
        const err = await orderRes.json();
        throw new Error(err.error || "Failed to create order");
      }

      const orderData = await orderRes.json();

      if (!window.Razorpay) {
        throw new Error("Payment service is loading. Please try again in a moment.");
      }

      const options = {
        key: orderData.key_id,
        amount: orderData.amount,
        currency: orderData.currency,
        name: "EAMCET Prep Portal",
        description: `${planKey === "practice" ? "Practice" : "Pro"} Plan`,
        order_id: orderData.order_id,
        handler: async function (response: any) {
          try {
            const verifyRes = await fetch(`${API_BASE}/payments/verify`, {
              method: "POST",
              headers: { "Content-Type": "application/json", ...getAuthHeaders() },
              body: JSON.stringify({
                razorpay_order_id: response.razorpay_order_id,
                razorpay_payment_id: response.razorpay_payment_id,
                razorpay_signature: response.razorpay_signature,
              }),
            });

            if (!verifyRes.ok) {
              const err = await verifyRes.json();
              throw new Error(err.error || "Verification failed");
            }

            const result = await verifyRes.json();
            setSuccess(`Upgraded to ${result.plan_type === "practice" ? "Practice" : "Pro"} plan! You now have ${result.tests_total} total test credits.`);
            setProcessingPlan(null);

            const credRes = await fetch(`${API_BASE}/credits`, { headers: getAuthHeaders() });
            if (credRes.ok) setCredits(await credRes.json());
          } catch (err: any) {
            setError(err.message || "Payment verification failed. Please contact support.");
            setProcessingPlan(null);
          }
        },
        modal: {
          ondismiss: function () {
            setProcessingPlan(null);
          },
        },
        prefill: {
          email: user?.email || "",
        },
        theme: {
          color: "#2563eb",
        },
      };

      const rzp = new window.Razorpay(options);
      rzp.on("payment.failed", function (response: any) {
        setError(response.error?.description || "Payment failed. Please try again.");
        setProcessingPlan(null);
      });
      rzp.open();
    } catch (err: any) {
      setError(err.message || "Something went wrong. Please try again.");
      setProcessingPlan(null);
    }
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
        <div className="flex items-center gap-4">
          <Button variant="ghost" size="icon" onClick={() => setLocation("/dashboard")}>
            <ArrowLeft className="h-5 w-5" />
          </Button>
          <div>
            <h1 className="text-2xl sm:text-3xl font-bold tracking-tight">Choose Your Plan</h1>
            <p className="text-muted-foreground text-sm mt-1">Unlock more tests and features to boost your preparation</p>
          </div>
        </div>

        {currentPlan !== "free" && (
          <div className="bg-primary/5 border border-primary/20 rounded-lg px-4 py-3 flex items-center gap-3">
            <Badge className="capitalize">{currentPlan}</Badge>
            <span className="text-sm">
              You're on the <strong className="capitalize">{currentPlan}</strong> plan with{" "}
              <strong>{credits?.tests_remaining ?? 0}</strong> tests remaining
            </span>
          </div>
        )}

        {error && (
          <div className="bg-destructive/10 border border-destructive/30 rounded-lg px-4 py-3 flex items-center gap-3 text-destructive">
            <AlertCircle className="h-5 w-5 shrink-0" />
            <span className="text-sm">{error}</span>
          </div>
        )}

        {success && (
          <div className="bg-green-50 border border-green-200 rounded-lg px-4 py-3 flex items-center gap-3 text-green-700">
            <Check className="h-5 w-5 shrink-0" />
            <span className="text-sm">{success}</span>
          </div>
        )}

        <div className="grid md:grid-cols-3 gap-6">
          {plans.map((plan) => {
            const isCurrent = currentPlan === plan.key;
            const isDowngrade =
              (currentPlan === "pro" && plan.key !== "pro") ||
              (currentPlan === "practice" && plan.key === "free");
            const isProcessing = processingPlan === plan.key;

            return (
              <Card
                key={plan.key}
                className={`relative flex flex-col ${
                  plan.highlight
                    ? "border-primary shadow-lg ring-1 ring-primary/20"
                    : "border-border"
                } ${isCurrent ? "bg-primary/5" : ""}`}
              >
                {plan.highlight && (
                  <div className="absolute -top-3 left-1/2 -translate-x-1/2">
                    <Badge className="bg-primary text-white shadow-sm">Most Popular</Badge>
                  </div>
                )}
                {isCurrent && (
                  <div className="absolute -top-3 right-4">
                    <Badge variant="outline" className="bg-white">Current Plan</Badge>
                  </div>
                )}
                <CardHeader className="text-center pb-2">
                  <div className="mx-auto mb-2">{plan.icon}</div>
                  <CardTitle className="text-xl">{plan.name}</CardTitle>
                  <CardDescription>{plan.description}</CardDescription>
                  <div className="mt-3">
                    <span className="text-4xl font-bold">{plan.price}</span>
                    <span className="text-muted-foreground ml-1 text-sm">{plan.period}</span>
                  </div>
                </CardHeader>
                <CardContent className="flex-1 flex flex-col">
                  <ul className="space-y-3 flex-1 mb-6">
                    {plan.features.map((feature, i) => {
                      const isExclusion = feature.startsWith("No ");
                      return (
                        <li key={i} className={`flex items-start gap-2 text-sm ${isExclusion ? "text-muted-foreground" : ""}`}>
                          {isExclusion ? (
                            <X className="h-4 w-4 text-red-400 mt-0.5 shrink-0" />
                          ) : (
                            <Check className="h-4 w-4 text-green-500 mt-0.5 shrink-0" />
                          )}
                          <span>{feature}</span>
                        </li>
                      );
                    })}
                  </ul>
                  <Button
                    className="w-full"
                    variant={plan.highlight ? "default" : "outline"}
                    disabled={isCurrent || isDowngrade || isProcessing}
                    onClick={() => handleUpgrade(plan.key)}
                  >
                    {isProcessing ? (
                      <><Loader2 className="h-4 w-4 mr-2 animate-spin" /> Processing...</>
                    ) : isCurrent ? (
                      "Current Plan"
                    ) : isDowngrade ? (
                      "—"
                    ) : (
                      plan.buttonText
                    )}
                  </Button>
                </CardContent>
              </Card>
            );
          })}
        </div>

        <div className="text-center text-sm text-muted-foreground space-y-1">
          <p>Payments are securely processed through Razorpay.</p>
          <p>Have an institution access code? <button onClick={() => setLocation("/institution")} className="text-primary underline underline-offset-2">Join here</button> for instant Pro access.</p>
        </div>
      </div>
    </AppLayout>
  );
}
