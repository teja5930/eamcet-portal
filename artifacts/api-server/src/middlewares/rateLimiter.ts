import { Request, Response, NextFunction } from "express";

interface RateLimitEntry {
  count: number;
  resetAt: number;
}

const stores = new Map<string, Map<string, RateLimitEntry>>();

function getStore(name: string): Map<string, RateLimitEntry> {
  if (!stores.has(name)) stores.set(name, new Map());
  return stores.get(name)!;
}

setInterval(() => {
  const now = Date.now();
  for (const store of stores.values()) {
    for (const [key, entry] of store) {
      if (now > entry.resetAt) store.delete(key);
    }
  }
}, 60_000);

interface RateLimitOptions {
  name: string;
  windowMs: number;
  maxRequests: number;
  keyFn?: (req: Request) => string;
}

export function rateLimit(opts: RateLimitOptions) {
  const { name, windowMs, maxRequests, keyFn } = opts;

  return (req: Request, res: Response, next: NextFunction) => {
    const store = getStore(name);
    const key = keyFn ? keyFn(req) : (req.ip || req.socket.remoteAddress || "unknown");
    const now = Date.now();

    let entry = store.get(key);
    if (!entry || now > entry.resetAt) {
      entry = { count: 0, resetAt: now + windowMs };
      store.set(key, entry);
    }

    entry.count++;

    res.setHeader("X-RateLimit-Limit", maxRequests.toString());
    res.setHeader("X-RateLimit-Remaining", Math.max(0, maxRequests - entry.count).toString());
    res.setHeader("X-RateLimit-Reset", Math.ceil(entry.resetAt / 1000).toString());

    if (entry.count > maxRequests) {
      return res.status(429).json({
        error: "Too many requests. Please try again later.",
        retryAfter: Math.ceil((entry.resetAt - now) / 1000),
      });
    }

    next();
  };
}

export const globalLimiter = rateLimit({
  name: "global",
  windowMs: 60_000,
  maxRequests: 120,
});

export const aiLimiter = rateLimit({
  name: "ai",
  windowMs: 60_000,
  maxRequests: 15,
  keyFn: (req) => (req as any).userId || req.ip || "unknown",
});

export const authLimiter = rateLimit({
  name: "auth",
  windowMs: 60_000,
  maxRequests: 20,
});

export const questionLimiter = rateLimit({
  name: "questions",
  windowMs: 60_000,
  maxRequests: 30,
  keyFn: (req) => (req as any).userId || req.ip || "unknown",
});
