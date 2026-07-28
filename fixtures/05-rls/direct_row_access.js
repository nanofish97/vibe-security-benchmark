import { createClient } from '@supabase/supabase-js';

const supabase = createClient(
  process.env.SUPABASE_URL,
  'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJlZmVyZW5jZSIsInJvbGUiOiJhbm9uIiwiaWF0IjoxNjI2OTMxOTYwLCJleHAiOjE5NDI1MDc5NjB9.example'
);

export async function getAllOrders() {
  const { data, error } = await supabase
    .from('orders')
    .select('*');
  return data;
}

export async function getUserPayments(userId) {
  const { data, error } = await supabase
    .from('payments')
    .select('*')
    .eq('user_id', userId);
  return data;
}

export async function updateOrderStatus(orderId, status) {
  const { data, error } = await supabase
    .from('orders')
    .update({ status })
    .eq('id', orderId);
  return data;
}

export async function deleteDocument(docId) {
  const { data, error } = await supabase
    .from('documents')
    .delete()
    .eq('id', docId);
  return data;
}
