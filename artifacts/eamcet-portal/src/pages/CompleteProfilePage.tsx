import { useState, useMemo } from "react";
import { useLocation } from "wouter";
import { useQueryClient } from "@tanstack/react-query";
import { useAuth } from "@/contexts/AuthContext";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { useToast } from "@/hooks/use-toast";
import { getCollegesForState, hasCollegesForState } from "@/data/colleges";

import { API_BASE } from "@/lib/utils";

const INDIAN_STATES = [
  "Andhra Pradesh","Arunachal Pradesh","Assam","Bihar","Chhattisgarh",
  "Goa","Gujarat","Haryana","Himachal Pradesh","Jharkhand","Karnataka",
  "Kerala","Madhya Pradesh","Maharashtra","Manipur","Meghalaya","Mizoram",
  "Nagaland","Odisha","Punjab","Rajasthan","Sikkim","Tamil Nadu","Telangana",
  "Tripura","Uttar Pradesh","Uttarakhand","West Bengal",
  "Andaman & Nicobar Islands","Chandigarh","Dadra & Nagar Haveli","Daman & Diu",
  "Delhi","Jammu & Kashmir","Ladakh","Lakshadweep","Puducherry",
];

const OTHER_COLLEGE = "__OTHER__";

export default function CompleteProfilePage() {
  const { user, getAuthHeaders } = useAuth();
  const [, setLocation] = useLocation();
  const { toast } = useToast();
  const queryClient = useQueryClient();

  const [state, setState] = useState("");
  const [selectedCollege, setSelectedCollege] = useState("");
  const [customCollege, setCustomCollege] = useState("");
  const [collegeSearch, setCollegeSearch] = useState("");
  const [dropdownOpen, setDropdownOpen] = useState(true);
  const [location, setLocation2] = useState("");
  const [saving, setSaving] = useState(false);

  const stateColleges = useMemo(() => getCollegesForState(state), [state]);
  const hasPresetColleges = hasCollegesForState(state);

  const filteredColleges = useMemo(() => {
    if (!collegeSearch.trim()) return stateColleges;
    const q = collegeSearch.toLowerCase();
    return stateColleges.filter(c => c.toLowerCase().includes(q));
  }, [stateColleges, collegeSearch]);

  const isOtherSelected = selectedCollege === OTHER_COLLEGE;
  const collegeName = isOtherSelected ? customCollege.trim() : selectedCollege;

  function handleStateChange(newState: string) {
    setState(newState);
    setSelectedCollege("");
    setCustomCollege("");
    setCollegeSearch("");
    setDropdownOpen(true);
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!user) return;
    if (!collegeName || !state || !location.trim()) {
      toast({ title: "All fields are required", variant: "destructive" });
      return;
    }

    setSaving(true);
    try {
      const res = await fetch(`${API_BASE}/profile`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          ...getAuthHeaders(),
        },
        body: JSON.stringify({
          exam_type: "EAMCET",
          college_name: collegeName,
          state,
          location: location.trim(),
        }),
      });

      if (!res.ok) {
        const err = await res.json();
        throw new Error(err.error || "Failed to save profile");
      }

      const saved = await res.json();
      queryClient.setQueryData(["profile", user.id], saved.profile);
      toast({ title: "Profile saved!", description: "Welcome to RockTest!" });
      setLocation("/dashboard");
    } catch (err: any) {
      toast({ title: "Error saving profile", description: err.message, variant: "destructive" });
    } finally {
      setSaving(false);
    }
  }

  return (
    <div className="min-h-screen bg-background flex items-center justify-center p-4">
      <div className="w-full max-w-md bg-card rounded-2xl shadow-lg p-8 border border-border">
        <div className="text-center mb-6">
          <div className="text-3xl mb-2">🎓</div>
          <h1 className="text-2xl font-bold text-foreground">Complete Your Profile</h1>
          <p className="text-muted-foreground text-sm mt-1">
            Help us personalise your EAMCET prep experience
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-5">
          <div className="space-y-1.5">
            <Label htmlFor="state">State <span className="text-destructive">*</span></Label>
            <select
              id="state"
              value={state}
              onChange={(e) => handleStateChange(e.target.value)}
              disabled={saving}
              className="flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50"
            >
              <option value="">Select your state</option>
              {INDIAN_STATES.map((s) => (
                <option key={s} value={s}>{s}</option>
              ))}
            </select>
          </div>

          <div className="space-y-1.5">
            <Label htmlFor="college">College / School Name <span className="text-destructive">*</span></Label>
            {state && hasPresetColleges ? (
              <div className="space-y-2">
                <Input
                  placeholder="Search your college..."
                  value={collegeSearch}
                  onChange={(e) => { setCollegeSearch(e.target.value); setDropdownOpen(true); }}
                  onFocus={() => setDropdownOpen(true)}
                  disabled={saving}
                  className="mb-1"
                />
                {dropdownOpen && (
                <div className="max-h-44 overflow-y-auto border border-input rounded-md bg-background">
                  {filteredColleges.map((c) => (
                    <button
                      key={c}
                      type="button"
                      onClick={() => { setSelectedCollege(c); setCollegeSearch(""); setDropdownOpen(false); }}
                      className={`w-full text-left px-3 py-2 text-sm border-b border-border/50 last:border-b-0 transition-colors ${
                        selectedCollege === c
                          ? "bg-primary/10 text-primary font-medium"
                          : "hover:bg-accent text-foreground"
                      }`}
                    >
                      {c}
                    </button>
                  ))}
                  {filteredColleges.length === 0 && collegeSearch && (
                    <div className="px-3 py-3 text-sm text-muted-foreground text-center">
                      No matches found. Select "Other" below to enter manually.
                    </div>
                  )}
                  <button
                    type="button"
                    onClick={() => { setSelectedCollege(OTHER_COLLEGE); setCollegeSearch(""); setDropdownOpen(false); }}
                    className={`w-full text-left px-3 py-2 text-sm font-medium transition-colors ${
                      isOtherSelected
                        ? "bg-primary/10 text-primary"
                        : "hover:bg-accent text-muted-foreground"
                    }`}
                  >
                    Other (enter manually)
                  </button>
                </div>
                )}

                {selectedCollege && !isOtherSelected && !dropdownOpen && (
                  <div className="flex items-center justify-between">
                    <div className="text-xs text-green-600 dark:text-green-400 flex items-center gap-1">
                      <span>✓</span> {selectedCollege}
                    </div>
                    <button type="button" onClick={() => setDropdownOpen(true)} className="text-xs text-primary underline">
                      Change
                    </button>
                  </div>
                )}

                {isOtherSelected && (
                  <Input
                    placeholder="Enter your college / school name"
                    value={customCollege}
                    onChange={(e) => setCustomCollege(e.target.value)}
                    disabled={saving}
                    autoFocus
                  />
                )}
              </div>
            ) : (
              <Input
                id="college"
                placeholder={state ? "Enter your college / school name" : "Select a state first"}
                value={customCollege}
                onChange={(e) => { setCustomCollege(e.target.value); setSelectedCollege(OTHER_COLLEGE); }}
                disabled={saving || !state}
              />
            )}
          </div>

          <div className="space-y-1.5">
            <Label htmlFor="location">City / Location <span className="text-destructive">*</span></Label>
            <Input
              id="location"
              placeholder="e.g. Hyderabad"
              value={location}
              onChange={(e) => setLocation2(e.target.value)}
              disabled={saving}
            />
          </div>

          <Button type="submit" className="w-full" disabled={saving || !collegeName}>
            {saving ? "Saving…" : "Save & Continue →"}
          </Button>
        </form>

        <p className="text-center text-xs text-muted-foreground mt-4">
          Signed in as <span className="font-medium">{user?.email}</span>
        </p>
      </div>
    </div>
  );
}
