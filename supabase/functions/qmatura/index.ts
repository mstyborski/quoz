// Q Matura: Edge Function w Supabase. Adres: https://<projekt>.supabase.co/functions/v1/qmatura
// verify_jwt = false (supabase/config.toml): strony nie wysyłają żadnego klucza, uprawnienia sprawdza handle().
import { db } from '../_shared/wspolne.ts';
import { handle } from './app.ts';

Deno.serve((req) => handle(req, db(), (k) => Deno.env.get(k)));
