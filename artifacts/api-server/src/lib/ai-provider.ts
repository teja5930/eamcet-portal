import OpenAI from "openai";
import { GoogleGenAI } from "@google/genai";

export interface AIProvider {
  generate(prompt: string): Promise<string>;
  name: string;
}

function createOpenAIProvider(): AIProvider {
  const apiKey = process.env.OPEN_API_KEY;
  if (!apiKey) throw new Error("OPEN_API_KEY not set");

  const client = new OpenAI({ apiKey });
  const model = process.env.AI_MODEL || "gpt-4o-mini";

  return {
    name: `openai/${model}`,
    async generate(prompt: string): Promise<string> {
      const response = await client.chat.completions.create({
        model,
        messages: [{ role: "user", content: prompt }],
        max_tokens: 800,
      });
      return response.choices[0]?.message?.content ?? "Unable to generate explanation.";
    },
  };
}

function createGeminiProvider(): AIProvider {
  const apiKey = process.env.GEMINI_API_KEY;
  if (!apiKey) throw new Error("GEMINI_API_KEY not set");

  const ai = new GoogleGenAI({ apiKey });
  const model = process.env.AI_MODEL || "gemini-2.0-flash";

  return {
    name: `gemini/${model}`,
    async generate(prompt: string): Promise<string> {
      const response = await ai.models.generateContent({
        model,
        contents: prompt,
        config: { maxOutputTokens: 800 },
      });
      return response.text ?? "Unable to generate explanation.";
    },
  };
}

const PROVIDERS: Record<string, () => AIProvider> = {
  openai: createOpenAIProvider,
  gemini: createGeminiProvider,
};

let cachedProvider: AIProvider | null = null;

export function getAIProvider(): AIProvider {
  if (cachedProvider) return cachedProvider;

  const providerName = (process.env.AI_PROVIDER || "openai").toLowerCase();
  const factory = PROVIDERS[providerName];

  if (!factory) {
    throw new Error(`Unknown AI_PROVIDER: "${providerName}". Supported: ${Object.keys(PROVIDERS).join(", ")}`);
  }

  cachedProvider = factory();
  return cachedProvider;
}
