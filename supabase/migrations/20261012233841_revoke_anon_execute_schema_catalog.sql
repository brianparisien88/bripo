-- table list: no change
-- Already applied to the live project on 2026-10-12; recorded here so a rebuild
-- from these files doesn't restore the access. Safe to run again.
--
-- The init migration let the public (anon) key run schema_catalog() for the old
-- CI drift check. Nothing uses that access now: pr-checks.yml needs no key, and
-- tools/schema_snapshot.py formats a saved result instead of connecting.
revoke execute on function public.schema_catalog() from public, anon;
