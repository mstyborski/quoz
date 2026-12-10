// Q Pytania: Edge Function Supabase (Deno). Logika w app.ts, wspólna z lokalnym serwerem testowym.
import { db } from '../_shared/wspolne.ts';
import { handle } from './app.ts';

Deno.serve((req) => handle(req, db(), (k) => Deno.env.get(k)));
