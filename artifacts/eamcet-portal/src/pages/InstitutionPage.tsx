import { useState, useEffect } from "react";
import { useAuth } from "@/contexts/AuthContext";
import AppLayout from "@/components/AppLayout";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Building2, Users, Trophy, Clock, CheckCircle2, Copy, Plus, UserPlus, Key, MapPin } from "lucide-react";

import { API_BASE } from "@/lib/utils";

export default function InstitutionPage() {
  const { user, getAuthHeaders } = useAuth();
  const [memberships, setMemberships] = useState<any[]>([]);
  const [joinCode, setJoinCode] = useState("");
  const [joinStatus, setJoinStatus] = useState("");
  const [adminData, setAdminData] = useState<any>(null);
  const [memberList, setMemberList] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  const [createName, setCreateName] = useState("");
  const [createState, setCreateState] = useState("");
  const [createLocation, setCreateLocation] = useState("");
  const [createLimit, setCreateLimit] = useState("50");
  const [createStatus, setCreateStatus] = useState("");
  const [createdInstitution, setCreatedInstitution] = useState<any>(null);
  const [codeCopied, setCodeCopied] = useState<string | null>(null);

  useEffect(() => {
    loadMemberships();
  }, []);

  async function loadMemberships() {
    try {
      const res = await fetch(`${API_BASE}/institutions/my`, { headers: getAuthHeaders() });
      if (res.ok) {
        const data = await res.json();
        setMemberships(data);

        const admin = data.find((m: any) => m.role === "admin");
        if (admin?.institutions?.id) {
          const [resultsRes, membersRes] = await Promise.all([
            fetch(`${API_BASE}/institutions/${admin.institutions.id}/results`, { headers: getAuthHeaders() }),
            fetch(`${API_BASE}/institutions/${admin.institutions.id}/members`, { headers: getAuthHeaders() }),
          ]);
          if (resultsRes.ok) setAdminData(await resultsRes.json());
          if (membersRes.ok) setMemberList(await membersRes.json());
        }
      }
    } catch {}
    setLoading(false);
  }

  async function handleJoin() {
    if (!joinCode.trim()) return;
    setJoinStatus("joining");
    try {
      const res = await fetch(`${API_BASE}/institutions/join`, {
        method: "POST",
        headers: { "Content-Type": "application/json", ...getAuthHeaders() },
        body: JSON.stringify({ code: joinCode.trim() }),
      });
      const data = await res.json();
      if (res.ok) {
        setJoinStatus("success");
        setJoinCode("");
        loadMemberships();
      } else {
        setJoinStatus(data.error || "Failed to join");
      }
    } catch {
      setJoinStatus("Failed to join");
    }
  }

  async function handleCreate() {
    if (!createName.trim()) return;
    setCreateStatus("creating");
    try {
      const res = await fetch(`${API_BASE}/institutions`, {
        method: "POST",
        headers: { "Content-Type": "application/json", ...getAuthHeaders() },
        body: JSON.stringify({
          name: createName.trim(),
          state: createState.trim() || null,
          location: createLocation.trim() || null,
          student_limit: parseInt(createLimit) || 50,
        }),
      });
      const data = await res.json();
      if (res.ok) {
        setCreateStatus("success");
        setCreatedInstitution(data);
        setCreateName("");
        setCreateState("");
        setCreateLocation("");
        setCreateLimit("50");
        loadMemberships();
      } else {
        setCreateStatus(data.error || "Failed to create institution");
      }
    } catch {
      setCreateStatus("Failed to create institution");
    }
  }

  function copyCode(code: string) {
    navigator.clipboard.writeText(code);
    setCodeCopied(code);
    setTimeout(() => setCodeCopied(null), 2000);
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

  const isAdmin = memberships.some(m => m.role === "admin");
  const isMember = memberships.length > 0;
  const adminMembership = memberships.find(m => m.role === "admin");
  const adminInstitution = adminMembership?.institutions;

  return (
    <AppLayout>
      <div className="max-w-5xl mx-auto p-6 md:p-10 space-y-8">
        <h1 className="text-3xl font-bold tracking-tight">Institution</h1>

        {createdInstitution && (
          <Card className="border-green-500/30 bg-green-500/5">
            <CardHeader>
              <CardTitle className="flex items-center gap-2 text-green-700">
                <CheckCircle2 className="h-5 w-5" /> Institution Created!
              </CardTitle>
              <CardDescription>Share this access code with your students so they can join</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="flex items-center gap-3 mb-4">
                <div className="bg-white border-2 border-green-300 rounded-lg px-6 py-3 font-mono text-2xl font-bold tracking-widest text-green-800">
                  {createdInstitution.code}
                </div>
                <Button variant="outline" size="sm" onClick={() => copyCode(createdInstitution.code)} className="shrink-0">
                  {codeCopied === createdInstitution.code ? <><CheckCircle2 className="h-4 w-4 mr-1" /> Copied</> : <><Copy className="h-4 w-4 mr-1" /> Copy Code</>}
                </Button>
              </div>
              <div className="text-sm text-muted-foreground space-y-1">
                <p><span className="font-medium">{createdInstitution.name}</span></p>
                <p>Student limit: {createdInstitution.student_limit} students</p>
                <p>Each student gets Pro access (30 tests) when they join with this code.</p>
              </div>
            </CardContent>
          </Card>
        )}

        {!isMember && !createdInstitution && (
          <Tabs defaultValue="join" className="w-full">
            <TabsList className="grid w-full max-w-md grid-cols-2">
              <TabsTrigger value="join"><UserPlus className="h-4 w-4 mr-2" /> Join College</TabsTrigger>
              <TabsTrigger value="create"><Plus className="h-4 w-4 mr-2" /> Register College</TabsTrigger>
            </TabsList>

            <TabsContent value="join">
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <UserPlus className="h-5 w-5" /> Join Your College
                  </CardTitle>
                  <CardDescription>Enter the access code provided by your college to get institution-sponsored Pro access (30 tests)</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="flex gap-3 max-w-md">
                    <Input
                      placeholder="Enter college code (e.g. SREC-A1B2)"
                      value={joinCode}
                      onChange={(e) => { setJoinCode(e.target.value.toUpperCase()); setJoinStatus(""); }}
                    />
                    <Button onClick={handleJoin} disabled={!joinCode.trim() || joinStatus === "joining"}>
                      {joinStatus === "joining" ? "Joining..." : "Join"}
                    </Button>
                  </div>
                  {joinStatus === "success" && (
                    <p className="text-sm text-green-600 mt-2 flex items-center gap-1">
                      <CheckCircle2 className="h-4 w-4" /> Successfully joined! You now have Pro access (30 tests).
                    </p>
                  )}
                  {joinStatus && joinStatus !== "success" && joinStatus !== "joining" && (
                    <p className="text-sm text-red-500 mt-2">{joinStatus}</p>
                  )}
                </CardContent>
              </Card>
            </TabsContent>

            <TabsContent value="create">
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Building2 className="h-5 w-5" /> Register Your College
                  </CardTitle>
                  <CardDescription>Register your institution to get a unique access code for your students</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4 max-w-md">
                    <div>
                      <label className="text-sm font-medium mb-1.5 block">College Name *</label>
                      <Input
                        placeholder="e.g. SREC, JNTU Hyderabad"
                        value={createName}
                        onChange={(e) => setCreateName(e.target.value)}
                      />
                    </div>
                    <div className="grid grid-cols-2 gap-3">
                      <div>
                        <label className="text-sm font-medium mb-1.5 block">State</label>
                        <Input
                          placeholder="e.g. Telangana"
                          value={createState}
                          onChange={(e) => setCreateState(e.target.value)}
                        />
                      </div>
                      <div>
                        <label className="text-sm font-medium mb-1.5 block">City / Location</label>
                        <Input
                          placeholder="e.g. Warangal"
                          value={createLocation}
                          onChange={(e) => setCreateLocation(e.target.value)}
                        />
                      </div>
                    </div>
                    <div>
                      <label className="text-sm font-medium mb-1.5 block">Student Limit</label>
                      <Input
                        type="number"
                        placeholder="50"
                        value={createLimit}
                        onChange={(e) => setCreateLimit(e.target.value)}
                        min="1"
                        max="1000"
                      />
                      <p className="text-xs text-muted-foreground mt-1">Maximum students who can join using the access code</p>
                    </div>
                    <Button onClick={handleCreate} disabled={!createName.trim() || createStatus === "creating"} className="w-full">
                      {createStatus === "creating" ? "Creating..." : "Register Institution"}
                    </Button>
                    {createStatus && createStatus !== "creating" && createStatus !== "success" && (
                      <p className="text-sm text-red-500">{createStatus}</p>
                    )}
                  </div>
                </CardContent>
              </Card>
            </TabsContent>
          </Tabs>
        )}

        {isMember && !isAdmin && (
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Building2 className="h-5 w-5 text-green-500" /> Your Institution
              </CardTitle>
            </CardHeader>
            <CardContent>
              {memberships.map((m, i) => (
                <div key={i} className="flex items-center justify-between p-3 rounded-lg border">
                  <div>
                    <div className="font-medium">{(m.institutions as any)?.name ?? "Institution"}</div>
                    <div className="text-sm text-muted-foreground flex items-center gap-1">
                      <MapPin className="h-3 w-3" />
                      {(m.institutions as any)?.state}{(m.institutions as any)?.location ? ` · ${(m.institutions as any).location}` : ""}
                    </div>
                  </div>
                  <Badge variant="secondary">{m.role}</Badge>
                </div>
              ))}
            </CardContent>
          </Card>
        )}

        {isAdmin && (
          <>
            <Card className="border-primary/20">
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Building2 className="h-5 w-5 text-primary" /> {adminInstitution?.name}
                </CardTitle>
                <CardDescription className="flex items-center gap-1">
                  <MapPin className="h-3 w-3" />
                  {adminInstitution?.state}{adminInstitution?.location ? ` · ${adminInstitution.location}` : ""}
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="flex items-center gap-3">
                  <div className="flex items-center gap-2 text-sm text-muted-foreground">
                    <Key className="h-4 w-4" /> Access Code:
                  </div>
                  <div className="bg-muted rounded-md px-4 py-2 font-mono text-lg font-bold tracking-widest">
                    {adminInstitution?.code}
                  </div>
                  <Button variant="ghost" size="sm" onClick={() => copyCode(adminInstitution?.code)}>
                    {codeCopied === adminInstitution?.code ? <CheckCircle2 className="h-4 w-4 text-green-500" /> : <Copy className="h-4 w-4" />}
                  </Button>
                </div>
                <p className="text-xs text-muted-foreground mt-2">Share this code with students so they can join and get Pro access (30 tests)</p>
              </CardContent>
            </Card>

            <div className="grid sm:grid-cols-3 gap-4">
              <Card>
                <CardContent className="pt-6">
                  <div className="flex items-center gap-2 text-sm text-muted-foreground mb-1">
                    <Users className="h-4 w-4" /> Students
                  </div>
                  <div className="text-3xl font-bold">{adminData?.members ?? memberList.length}</div>
                </CardContent>
              </Card>
              <Card>
                <CardContent className="pt-6">
                  <div className="flex items-center gap-2 text-sm text-muted-foreground mb-1">
                    <Trophy className="h-4 w-4" /> Avg Accuracy
                  </div>
                  <div className="text-3xl font-bold">{adminData?.aggregate?.avg_accuracy ?? 0}%</div>
                </CardContent>
              </Card>
              <Card>
                <CardContent className="pt-6">
                  <div className="flex items-center gap-2 text-sm text-muted-foreground mb-1">
                    <Clock className="h-4 w-4" /> Total Tests
                  </div>
                  <div className="text-3xl font-bold">{adminData?.total_tests ?? 0}</div>
                </CardContent>
              </Card>
            </div>

            {memberList.length > 0 && (
              <Card>
                <CardHeader>
                  <CardTitle className="text-lg flex items-center gap-2">
                    <Users className="h-5 w-5" /> Members ({memberList.length})
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-2">
                    {memberList.map((m: any, i: number) => (
                      <div key={i} className="flex items-center justify-between p-3 rounded-lg border text-sm">
                        <div className="flex items-center gap-3">
                          <div className="w-8 h-8 rounded-full bg-primary/10 flex items-center justify-center text-xs font-bold text-primary">
                            {m.user_id?.substring(0, 2).toUpperCase()}
                          </div>
                          <div>
                            <span className="font-mono text-xs text-muted-foreground">{m.user_id?.substring(0, 8)}...</span>
                            {m.student_profiles?.college_name && (
                              <div className="text-xs text-muted-foreground">{m.student_profiles.college_name}</div>
                            )}
                          </div>
                        </div>
                        <div className="flex items-center gap-3">
                          <Badge variant={m.role === "admin" ? "default" : "secondary"} className="text-xs">{m.role}</Badge>
                          <span className="text-xs text-muted-foreground">
                            {m.joined_at ? new Date(m.joined_at).toLocaleDateString() : ""}
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}

            {adminData?.sessions && adminData.sessions.length > 0 && (
              <Card>
                <CardHeader><CardTitle className="text-lg">Recent Student Sessions</CardTitle></CardHeader>
                <CardContent>
                  <div className="space-y-2">
                    {adminData.sessions.slice(0, 20).map((s: any, i: number) => (
                      <div key={i} className="flex items-center justify-between p-3 rounded-lg border text-sm">
                        <span className="text-muted-foreground font-mono text-xs">{s.student_id.substring(0, 8)}...</span>
                        <div className="flex items-center gap-4">
                          <span className="font-medium">{s.accuracy_percent?.toFixed(0)}%</span>
                          <span className="text-muted-foreground">{s.avg_time_per_question?.toFixed(1)}s</span>
                          <span className="text-xs text-muted-foreground">{new Date(s.created_at).toLocaleDateString()}</span>
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}
          </>
        )}
      </div>
    </AppLayout>
  );
}
