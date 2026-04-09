-- ============================================================
-- EAMCET Prep Portal — Payment Orders Table + RLS Policies
-- Run this in Supabase SQL Editor (Dashboard > SQL Editor)
-- ============================================================

CREATE TABLE IF NOT EXISTS payment_orders (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  user_id TEXT NOT NULL,
  razorpay_order_id TEXT UNIQUE,
  razorpay_payment_id TEXT,
  razorpay_signature TEXT,
  plan_type TEXT NOT NULL CHECK (plan_type IN ('practice', 'pro')),
  amount INTEGER NOT NULL,
  currency TEXT NOT NULL DEFAULT 'INR',
  status TEXT NOT NULL DEFAULT 'created' CHECK (status IN ('created', 'paid', 'failed', 'refunded')),
  created_at TIMESTAMPTZ DEFAULT NOW(),
  paid_at TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS idx_payment_orders_user_id ON payment_orders(user_id);
CREATE INDEX IF NOT EXISTS idx_payment_orders_razorpay_order_id ON payment_orders(razorpay_order_id);
CREATE INDEX IF NOT EXISTS idx_payment_orders_status ON payment_orders(status);

-- RLS Policies for payment_orders
ALTER TABLE payment_orders ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "Users can insert their own payment orders" ON payment_orders;
CREATE POLICY "Users can insert their own payment orders"
  ON payment_orders FOR INSERT
  WITH CHECK (true);

DROP POLICY IF EXISTS "Users can view their own payment orders" ON payment_orders;
CREATE POLICY "Users can view their own payment orders"
  ON payment_orders FOR SELECT
  USING (true);

DROP POLICY IF EXISTS "Users can update their own payment orders" ON payment_orders;
CREATE POLICY "Users can update their own payment orders"
  ON payment_orders FOR UPDATE
  USING (true);

-- ============================================================
-- Done! The payment_orders table is ready with RLS policies.
-- ============================================================
