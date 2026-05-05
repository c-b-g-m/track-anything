-- Track Anything — Supabase schema
-- Identical between Python and TypeScript implementations.
-- Run this once in your Supabase SQL editor.
-- Canonical copy: implementations/python/outputs/dashboard/schema.sql

-- ----------------------------------------------------------------
-- articles: one row per unique article seen by the pipeline
-- ----------------------------------------------------------------
create table if not exists articles (
    id              bigserial primary key,
    url             text not null,
    url_canonical   text not null unique,
    title           text not null,
    source          text not null,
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

create table if not exists themes (
    id          text primary key,
    description text,
    created_at  timestamptz not null default now()
);

create table if not exists entities (
    id          bigserial primary key,
    name        text not null unique,
    kind        text,
    created_at  timestamptz not null default now()
);

create table if not exists article_themes (
    article_id bigint references articles(id) on delete cascade,
    theme_id   text references themes(id) on delete cascade,
    primary key (article_id, theme_id)
);

create table if not exists article_entities (
    article_id bigint references articles(id) on delete cascade,
    entity_id  bigint references entities(id) on delete cascade,
    primary key (article_id, entity_id)
);

create table if not exists pipeline_runs (
    id                bigserial primary key,
    started_at        timestamptz not null default now(),
    ended_at          timestamptz,
    articles_found    int default 0,
    articles_kept     int default 0,
    articles_dropped  int default 0,
    error             text
);

-- RLS enabled with NO policies. Pipeline writes and dashboard reads
-- both use SUPABASE_SERVICE_ROLE_KEY (server-side only). Do NOT
-- expose that key to the browser. See the canonical Python copy of
-- this file for the full rationale and the alternative (anon-key)
-- pattern.
alter table articles enable row level security;
alter table themes enable row level security;
alter table entities enable row level security;
alter table article_themes enable row level security;
alter table article_entities enable row level security;
alter table pipeline_runs enable row level security;
