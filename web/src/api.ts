export interface Issue {
  id: string;
  ruleId: string;
  title: string;
  severity: string;
  filePath: string;
  lineStart: number;
  lineEnd: number;
  confidence: number;
  tags: string[];
  explanation?: string;
  suggestion?: string;
  codeFrame?: string;
}

export interface TestSuggestion {
  title: string;
  description: string;
  filePath: string;
  rationale: string;
  content: string;
}

export interface ReviewMetrics {
  files: number;
  functions: number;
  avgComplexity: number;
}

export interface ReviewResult {
  issues: Issue[];
  tests: TestSuggestion[];
  metrics: ReviewMetrics;
}

export async function reviewFiles(files: File[]): Promise<ReviewResult> {
  const form = new FormData();
  files.forEach(f => form.append("files", f, f.name));
  const res = await fetch("/api/review", { method: "POST", body: form });
  if (!res.ok) throw new Error("Review failed");
  return await res.json();
}

export async function repairFiles(files: File[]) {
  const form = new FormData();
  files.forEach(f => form.append("files", f, f.name));
  const res = await fetch("/api/repair", { method: "POST", body: form });
  if (!res.ok) throw new Error("Repair failed");
  return await res.json(); // { zip_base64: hex, meta: {applied, diffs, metrics} }
}

export function hexToBlob(hex: string, mime="application/zip"): Blob {
  const bytes = new Uint8Array(hex.length / 2);
  for (let i=0; i<bytes.length; i++) bytes[i] = parseInt(hex.substr(i*2, 2), 16);
  return new Blob([bytes], { type: mime });
}
