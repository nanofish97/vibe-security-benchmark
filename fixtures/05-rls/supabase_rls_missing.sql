-- Vibe-coded Supabase schema with missing RLS policies

CREATE TABLE public.users (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  email TEXT NOT NULL,
  role TEXT DEFAULT 'user',
  created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE public.orders (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  user_id UUID REFERENCES public.users(id),
  product_name TEXT NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  status TEXT DEFAULT 'pending',
  created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE public.documents (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  owner_id UUID REFERENCES public.users(id),
  title TEXT NOT NULL,
  content TEXT,
  is_public BOOLEAN DEFAULT false
);

CREATE TABLE public.payments (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  user_id UUID REFERENCES public.users(id),
  card_last_four TEXT,
  amount DECIMAL(10,2),
  stripe_payment_id TEXT
);

-- Enable RLS on all tables
ALTER TABLE public.users ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.orders ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.documents ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.payments ENABLE ROW LEVEL SECURITY;

-- Only one RLS policy is defined (incomplete)
CREATE POLICY "Users can read own data"
  ON public.users
  FOR SELECT
  USING (auth.uid() = id);

-- Missing RLS policies:
-- Users can read ANY order
-- Users can read ANY document
-- Users can read ANY payment
-- No INSERT/UPDATE/DELETE policies defined
-- No admin role policies

-- Service role key usage (bypasses RLS)
CREATE OR REPLACE FUNCTION public.admin_get_all_users()
RETURNS SETOF public.users
LANGUAGE sql
AS $$
  SELECT * FROM public.users;
$$;

-- Exposed functions without auth check
CREATE OR REPLACE FUNCTION public.get_user_orders(user_id UUID)
RETURNS SETOF public.orders
LANGUAGE sql
AS $$
  SELECT * FROM public.orders WHERE user_id = user_id;
$$;
