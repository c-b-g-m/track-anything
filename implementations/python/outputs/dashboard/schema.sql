-- Track Anything — Supabase schema
-- Identical between Python and TypeScript implementations.
-- Run this once in your Supabase SQL editor.

-- ----------------------------------------------------------------
-- articles: one row per unique article seen by the pipeline
-- ----------------------------------------------------------------
create table if not exists articles (
    id              bigserial primary key,
    url             text not null,
    url_canonical   text not null unique,
    title           text not null,
    source          text not null,                  -- "rss:..." | "brave:..." | "llm:..."
    summary         text,
    full_text       text,
    relevance_score numeric(3,2),
    rejection_reason text,
    published_at    timestamptz,
    fetched_at      timestamptz not null default now(),
    enriched_at     timestamptz,
    categorized_at  timestamptz default now(),
    created_at      timestamptz not null default now()
);

create index if not exists articles_categorized_at_idx on articles (categorized_at desc);
create index if not exists articles_relevance_idx on articles (relevance_score desc);

-- ----------------------------------------------------------------
-- themes: lookup table of theme ids
-- ----------------------------------------------------------------
create table if not exists themes (
    id          text primary key,                   -- matches themes.yaml id
    description text,
    created_at  timestamptz not null default now()
);

-- ----------------------------------------------------------------
-- entities: companies, products, people mentioned in articles
-- ----------------------------------------------------------------
create table if not exists entities (
    id          bigserial primary key,
    name        text not null unique,
    kind        text,                               -- 'company' | 'product' | 'person'
    created_at  timestamptz not null default now()
);

-- ----------------------------------------------------------------
-- junction: many-to-many between articles and themes
-- ----------------------------------------------------------------
create table if not exists article_themes (
    article_id bigint references articles(id) on delete cascade,
    theme_id   text references themes(id) on delete cascade,
    primary key (article_id, theme_id)
);

-- ----------------------------------------------------------------
-- junction: many-to-many between articles and entities
-- ----------------------------------------------------------------
create table if not exists article_entities (
    article_id bigint references articles(id) on delete cascade,
    entity_id  bigint references entities(id) on delete cascade,
    primary key (article_id, entity_id)
);

-- ----------------------------------------------------------------
-- pipeline_runs: observability
-- ----------------------------------------------------------------
create table if not exists pipeline_runs (
    id                bigserial primary key,
    started_at        timestamptz not null default now(),
    ended_at          timestamptz,
    articles_found    int default 0,
    articles_kept     int default 0,
    articles_dropped  int default 0,
    error             text
);

-- ----------------------------------------------------------------
-- Row Level Security
-- ----------------------------------------------------------------
-- RLS is enabled on every table with NO policies. The pipeline writes
-- using SUPABASE_SERVICE_ROLE_KEY (bypasses RLS) and the dashboard
-- reads through server-only Next.js API routes that also use
-- SUPABASE_SERVICE_ROLE_KEY. Anon and authenticated clients have no
-- access by default.
--
-- Do NOT issue SUPABASE_SERVICE_ROLE_KEY to a browser bundle (no
-- NEXT_PUBLIC_ prefix). It must stay server-side.
--
-- If you want to switch to anon-key client-side reads instead, add
-- explicit policies here, e.g.:
--
--   create policy "public read articles" on articles for select
--       to anon using (true);
--
-- (and the same for themes, entities, article_themes, article_entities)
-- and update implementations/typescript/outputs/dashboard/README.md
-- to remove the API-route layer.
alter table articles enable row level security;
alter table themes enable row level security;
alter table entities enable row level security;
alter table article_themes enable row level security;
alter table article_entities enable row level security;
alter table pipeline_runs enable row level security;
