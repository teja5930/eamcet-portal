const SENSITIVE_FIELDS = ["ai_explanation"];
const ANSWER_FIELDS = ["correct_answer", "correct_option"];

export function stripSensitive(question: any): any {
  if (!question) return question;
  const clean = { ...question };
  for (const field of SENSITIVE_FIELDS) {
    delete clean[field];
  }
  return clean;
}

export function stripAnswers(question: any): any {
  if (!question) return question;
  const clean = stripSensitive(question);
  for (const field of ANSWER_FIELDS) {
    delete clean[field];
  }
  return clean;
}

export function stripSensitiveList(questions: any[]): any[] {
  return (questions ?? []).map(stripSensitive);
}

export function stripAnswersList(questions: any[]): any[] {
  return (questions ?? []).map(stripAnswers);
}
