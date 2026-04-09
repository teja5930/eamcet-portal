import { Switch, Route, useLocation, Router as WouterRouter, Redirect } from 'wouter';
import { QueryClient, QueryClientProvider, useQueryClient } from "@tanstack/react-query";
import { Toaster } from "@/components/ui/toaster";
import { TooltipProvider } from "@/components/ui/tooltip";
import { AuthProvider, useAuth } from "@/contexts/AuthContext";

import LandingPage from "./pages/LandingPage";
import DashboardPage from "./pages/DashboardPage";
import MockTestPage from "./pages/MockTestPage";
import ReportPage from "./pages/ReportPage";
import CompleteProfilePage from "./pages/CompleteProfilePage";
import SignInPage from "./pages/SignInPage";
import SignUpPage from "./pages/SignUpPage";
import TestSelectionPage from "./pages/TestSelectionPage";
import AnalyticsPage from "./pages/AnalyticsPage";
import HistoryPage from "./pages/HistoryPage";
import InstitutionPage from "./pages/InstitutionPage";
import PricingPage from "./pages/PricingPage";
import HowAnalyticsPage from "./pages/HowAnalyticsPage";

import { useQuery } from "@tanstack/react-query";

import { API_BASE } from "@/lib/utils";
const basePath = import.meta.env.BASE_URL.replace(/\/$/, "");
const queryClient = new QueryClient();

function useProfile() {
  const { user, getAuthHeaders, refreshSession } = useAuth();
  return useQuery({
    queryKey: ["profile", user?.id],
    queryFn: async () => {
      if (!user) return null;
      let res = await fetch(`${API_BASE}/profile`, {
        headers: getAuthHeaders(),
      });
      if (res.status === 401) {
        const fresh = await refreshSession();
        if (!fresh) throw new Error("Session expired");
        res = await fetch(`${API_BASE}/profile`, {
          headers: { Authorization: `Bearer ${fresh.access_token}` },
        });
      }
      if (!res.ok) throw new Error(`Profile fetch failed: ${res.status}`);
      const data = await res.json();
      return data.profile ?? null;
    },
    enabled: !!user,
    staleTime: 5 * 60 * 1000,
    retry: 1,
  });
}

function ProfileGuardedRoute({ component: Component }: { component: React.ComponentType<any> }) {
  const { user } = useAuth();
  const { data: profile, isLoading, isFetching, isError } = useProfile();

  if (!user) return <Redirect to="/" />;
  if (isLoading || isFetching) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary" />
      </div>
    );
  }
  if (isError) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center space-y-3">
          <p className="text-muted-foreground">Something went wrong loading your profile.</p>
          <button onClick={() => window.location.reload()} className="text-primary underline text-sm cursor-pointer">
            Try again
          </button>
        </div>
      </div>
    );
  }
  if (!profile) return <Redirect to="/complete-profile" />;
  return <Component />;
}

function ProtectedRoute({ component: Component, requireProfile = true }: { component: React.ComponentType<any>; requireProfile?: boolean }) {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary" />
      </div>
    );
  }

  if (!user) return <Redirect to="/" />;
  if (requireProfile) return <ProfileGuardedRoute component={Component} />;
  return <Component />;
}

function HomeRedirect() {
  const { user, loading } = useAuth();
  if (loading) return null;
  if (user) return <Redirect to="/dashboard" />;
  return <LandingPage />;
}

function AppRoutes() {
  return (
    <QueryClientProvider client={queryClient}>
      <TooltipProvider>
        <Switch>
          <Route path="/" component={HomeRedirect} />
          <Route path="/sign-in" component={SignInPage} />
          <Route path="/sign-up" component={SignUpPage} />
          <Route path="/complete-profile" component={() => {
            const { user, loading } = useAuth();
            if (loading) return null;
            if (!user) return <Redirect to="/" />;
            return <CompleteProfilePage />;
          }} />
          <Route path="/dashboard" component={() => <ProtectedRoute component={DashboardPage} />} />
          <Route path="/tests" component={() => <ProtectedRoute component={TestSelectionPage} />} />
          <Route path="/mock-test" component={() => <ProtectedRoute component={MockTestPage} />} />
          <Route path="/analytics" component={() => <ProtectedRoute component={AnalyticsPage} />} />
          <Route path="/history" component={() => <ProtectedRoute component={HistoryPage} />} />
          <Route path="/institution" component={() => <ProtectedRoute component={InstitutionPage} />} />
          <Route path="/how-analytics" component={() => <ProtectedRoute component={HowAnalyticsPage} />} />
          <Route path="/pricing" component={PricingPage} />
          <Route path="/report/:sessionId" component={() => <ProtectedRoute component={ReportPage} />} />
        </Switch>
      </TooltipProvider>
      <Toaster />
    </QueryClientProvider>
  );
}

function App() {
  return (
    <WouterRouter base={basePath}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </WouterRouter>
  );
}

export default App;
