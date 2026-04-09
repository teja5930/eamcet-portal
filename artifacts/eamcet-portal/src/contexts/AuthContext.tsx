import { createContext, useContext, useEffect, useState, useCallback, useRef, ReactNode } from "react";
import type { User, Session } from "@supabase/supabase-js";
import { supabase } from "@/lib/supabase";

interface AuthContextType {
  user: User | null;
  session: Session | null;
  loading: boolean;
  signIn: (email: string, password: string) => Promise<{ error: string | null }>;
  signUp: (email: string, password: string, fullName?: string) => Promise<{ error: string | null; needsVerification?: boolean }>;
  signOut: () => Promise<void>;
  getAuthHeaders: () => Record<string, string>;
  refreshSession: () => Promise<Session | null>;
}

const AuthContext = createContext<AuthContextType | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [session, setSession] = useState<Session | null>(null);
  const [loading, setLoading] = useState(true);
  const sessionRef = useRef<Session | null>(null);

  useEffect(() => {
    supabase.auth.getSession().then(({ data: { session } }) => {
      sessionRef.current = session;
      setSession(session);
      setUser(session?.user ?? null);
      setLoading(false);
    });

    const { data: { subscription } } = supabase.auth.onAuthStateChange((_event, session) => {
      sessionRef.current = session;
      setSession(session);
      setUser(session?.user ?? null);
      setLoading(false);
    });

    return () => subscription.unsubscribe();
  }, []);

  useEffect(() => {
    if (!user) return;
    const interval = setInterval(async () => {
      const { data: { session: fresh } } = await supabase.auth.getSession();
      if (fresh) {
        sessionRef.current = fresh;
        setSession(fresh);
      }
    }, 4 * 60 * 1000);
    return () => clearInterval(interval);
  }, [user]);

  const refreshSession = useCallback(async (): Promise<Session | null> => {
    const { data: { session: fresh } } = await supabase.auth.getSession();
    if (fresh) {
      sessionRef.current = fresh;
      setSession(fresh);
      setUser(fresh.user);
    } else {
      sessionRef.current = null;
      setSession(null);
      setUser(null);
      await supabase.auth.signOut();
    }
    return fresh;
  }, []);

  const signIn = async (email: string, password: string) => {
    const { error } = await supabase.auth.signInWithPassword({ email, password });
    return { error: error?.message ?? null };
  };

  const signUp = async (email: string, password: string, fullName?: string) => {
    const { data, error } = await supabase.auth.signUp({
      email,
      password,
      options: fullName ? { data: { full_name: fullName } } : undefined,
    });
    if (error) return { error: error.message };
    return { error: null, needsVerification: !data.session };
  };

  const signOut = async () => {
    await supabase.auth.signOut();
  };

  const getAuthHeaders = useCallback((): Record<string, string> => {
    const s = sessionRef.current;
    if (!s?.access_token) return {};
    return { Authorization: `Bearer ${s.access_token}` };
  }, []);

  return (
    <AuthContext.Provider value={{ user, session, loading, signIn, signUp, signOut, getAuthHeaders, refreshSession }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}
