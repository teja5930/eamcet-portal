import { Link, useLocation } from "wouter";
import { useAuth } from "@/contexts/AuthContext";
import { Button } from "@/components/ui/button";
import { LayoutDashboard, FileText, BarChart3, GraduationCap, Building2, LogOut, Menu, X, CreditCard, History } from "lucide-react";
import { useState } from "react";

const navItems = [
  { href: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
  { href: "/tests", label: "Tests", icon: FileText },
  { href: "/analytics", label: "Analytics", icon: BarChart3 },
  { href: "/history", label: "History", icon: History },
  { href: "/pricing", label: "Pricing", icon: CreditCard },
  { href: "/institution", label: "Institution", icon: Building2 },
];

export default function AppLayout({ children }: { children: React.ReactNode }) {
  const { signOut } = useAuth();
  const [location, setLocation] = useLocation();
  const [mobileOpen, setMobileOpen] = useState(false);
  const [signingOut, setSigningOut] = useState(false);

  async function handleSignOut() {
    setSigningOut(true);
    try {
      await signOut();
      setLocation("/");
    } finally {
      setSigningOut(false);
    }
  }

  return (
    <div className="min-h-[100dvh] flex flex-col bg-background">
      <header className="h-14 flex items-center px-4 md:px-6 border-b border-border/50 bg-card shrink-0 z-30">
        <Link href="/dashboard">
          <span className="font-bold text-lg tracking-tight text-primary flex items-center gap-2">
            <GraduationCap className="h-5 w-5" />
            EAMCET Prep
          </span>
        </Link>

        <nav className="hidden md:flex items-center gap-1 ml-8">
          {navItems.map((item) => {
            const active = location === item.href || location.startsWith(item.href + "/");
            return (
              <Link key={item.href} href={item.href}>
                <button className={`flex items-center gap-2 px-3 py-1.5 rounded-md text-sm font-medium transition-colors ${active ? "bg-primary/10 text-primary" : "text-muted-foreground hover:text-foreground hover:bg-accent"}`}>
                  <item.icon className="h-4 w-4" />
                  {item.label}
                </button>
              </Link>
            );
          })}
        </nav>

        <div className="ml-auto flex items-center gap-2">
          <Button
            variant="ghost"
            size="sm"
            onClick={handleSignOut}
            disabled={signingOut}
            className="hidden md:flex text-muted-foreground hover:text-red-600 hover:bg-red-50 dark:hover:bg-red-950/30 active:scale-95 transition-all duration-150"
          >
            {signingOut ? (
              <><div className="h-4 w-4 mr-2 border-2 border-red-400 border-t-transparent rounded-full animate-spin" /> Signing out...</>
            ) : (
              <><LogOut className="h-4 w-4 mr-2" /> Sign out</>
            )}
          </Button>
          <button className="md:hidden p-2" onClick={() => setMobileOpen(!mobileOpen)}>
            {mobileOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
          </button>
        </div>
      </header>

      {mobileOpen && (
        <div className="md:hidden border-b border-border bg-card px-4 py-3 space-y-1 z-20">
          {navItems.map((item) => {
            const active = location === item.href;
            return (
              <Link key={item.href} href={item.href}>
                <button onClick={() => setMobileOpen(false)} className={`flex items-center gap-3 w-full px-3 py-2 rounded-md text-sm ${active ? "bg-primary/10 text-primary font-medium" : "text-muted-foreground"}`}>
                  <item.icon className="h-4 w-4" />
                  {item.label}
                </button>
              </Link>
            );
          })}
          <button
            onClick={handleSignOut}
            disabled={signingOut}
            className="flex items-center gap-3 w-full px-3 py-2 rounded-md text-sm text-red-500 hover:bg-red-50 dark:hover:bg-red-950/30 active:scale-[0.98] transition-all duration-150 disabled:opacity-50"
          >
            {signingOut ? (
              <><div className="h-4 w-4 border-2 border-red-400 border-t-transparent rounded-full animate-spin" /> Signing out...</>
            ) : (
              <><LogOut className="h-4 w-4" /> Sign out</>
            )}
          </button>
        </div>
      )}

      <main className="flex-1">{children}</main>
    </div>
  );
}
