import { Request, Response, NextFunction } from "express";

type Schema = Record<string, FieldRule>;

interface FieldRule {
  type: "string" | "number" | "boolean" | "array" | "object";
  required?: boolean;
  minLength?: number;
  maxLength?: number;
  min?: number;
  max?: number;
  pattern?: RegExp;
  items?: "string" | "number";
}

function validateField(key: string, value: any, rule: FieldRule): string | null {
  if (value === undefined || value === null || value === "") {
    if (rule.required) return `${key} is required`;
    return null;
  }

  if (rule.type === "string" && typeof value !== "string") return `${key} must be a string`;
  if (rule.type === "number" && typeof value !== "number") return `${key} must be a number`;
  if (rule.type === "boolean" && typeof value !== "boolean") return `${key} must be a boolean`;
  if (rule.type === "array" && !Array.isArray(value)) return `${key} must be an array`;
  if (rule.type === "object" && (typeof value !== "object" || Array.isArray(value))) return `${key} must be an object`;

  if (rule.type === "string" && typeof value === "string") {
    if (rule.minLength && value.length < rule.minLength) return `${key} must be at least ${rule.minLength} characters`;
    if (rule.maxLength && value.length > rule.maxLength) return `${key} must be at most ${rule.maxLength} characters`;
    if (rule.pattern && !rule.pattern.test(value)) return `${key} has invalid format`;
  }

  if (rule.type === "number" && typeof value === "number") {
    if (rule.min !== undefined && value < rule.min) return `${key} must be at least ${rule.min}`;
    if (rule.max !== undefined && value > rule.max) return `${key} must be at most ${rule.max}`;
  }

  if (rule.type === "array" && Array.isArray(value)) {
    if (rule.maxLength && value.length > rule.maxLength) return `${key} must have at most ${rule.maxLength} items`;
    if (rule.items) {
      for (let i = 0; i < value.length; i++) {
        if (typeof value[i] !== rule.items) return `${key}[${i}] must be a ${rule.items}`;
      }
    }
  }

  return null;
}

export function validateBody(schema: Schema) {
  return (req: Request, res: Response, next: NextFunction) => {
    const errors: string[] = [];
    const body = req.body ?? {};

    for (const [key, rule] of Object.entries(schema)) {
      const err = validateField(key, body[key], rule);
      if (err) errors.push(err);
    }

    if (errors.length > 0) {
      return res.status(400).json({ error: "Validation failed", details: errors });
    }

    next();
  };
}

export const sessionSchema: Schema = {
  test_session_id: { type: "string", required: true, minLength: 1, maxLength: 100 },
  total_score: { type: "number", required: true, min: 0 },
  total_time_seconds: { type: "number", required: true, min: 0 },
  responses: { type: "array", required: true, maxLength: 200 },
};

export const explainSchema: Schema = {
  question: { type: "string", required: true, minLength: 1, maxLength: 2000 },
  options: { type: "array", required: true },
  correct_answer: { type: "number", required: true, min: 1, max: 4 },
  selected_option: { type: "number", required: true, min: 1, max: 4 },
  question_id: { type: "string", required: false, maxLength: 100 },
  topic: { type: "string", required: false, maxLength: 200 },
  subject: { type: "string", required: false, maxLength: 200 },
};

export const institutionCreateSchema: Schema = {
  name: { type: "string", required: true, minLength: 2, maxLength: 200 },
  state: { type: "string", required: false, maxLength: 100 },
  location: { type: "string", required: false, maxLength: 200 },
  student_limit: { type: "number", required: false, min: 1, max: 10000 },
};

export const institutionJoinSchema: Schema = {
  code: { type: "string", required: true, minLength: 3, maxLength: 20 },
};

export const profileSchema: Schema = {
  college_name: { type: "string", required: true, minLength: 1, maxLength: 300 },
  state: { type: "string", required: true, minLength: 1, maxLength: 100 },
  location: { type: "string", required: true, minLength: 1, maxLength: 200 },
  exam_type: { type: "string", required: false, maxLength: 50 },
};

export const draftSchema: Schema = {
  subject: { type: "string", required: true, minLength: 1, maxLength: 100 },
  questions: { type: "array", required: false },
  answers: { type: "array", required: false },
  current_index: { type: "number", required: false, min: 0 },
  time_elapsed: { type: "number", required: false, min: 0 },
};

export const customQuestionsSchema: Schema = {
  subjects: { type: "array", required: false, maxLength: 10, items: "string" },
  topics: { type: "array", required: false, maxLength: 20, items: "string" },
  difficulties: { type: "array", required: false, maxLength: 5, items: "string" },
  count: { type: "number", required: false, min: 1, max: 100 },
};
