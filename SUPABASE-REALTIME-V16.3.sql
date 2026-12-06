-- VINIL DO MEU PREZADO — Realtime V16.3
-- Execute este bloco UMA VEZ no SQL Editor do projeto Supabase.
-- Ele apenas garante que collection_records esteja na publicação de Realtime.

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1
    FROM pg_publication_tables
    WHERE pubname = 'supabase_realtime'
      AND schemaname = 'public'
      AND tablename = 'collection_records'
  ) THEN
    ALTER PUBLICATION supabase_realtime ADD TABLE public.collection_records;
  END IF;
END $$;

-- Verificação: deve retornar collection_records.
SELECT pubname, schemaname, tablename
FROM pg_publication_tables
WHERE pubname = 'supabase_realtime'
  AND schemaname = 'public'
  AND tablename = 'collection_records';
