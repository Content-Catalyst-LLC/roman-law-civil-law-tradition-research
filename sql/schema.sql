CREATE TABLE IF NOT EXISTS article_maps (
  map_slug TEXT PRIMARY KEY,
  map_title TEXT NOT NULL,
  repo_name TEXT NOT NULL,
  cluster_url TEXT,
  article_map_url TEXT,
  description TEXT
);

CREATE TABLE IF NOT EXISTS planned_articles (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  map_slug TEXT NOT NULL,
  part TEXT NOT NULL,
  sequence INTEGER NOT NULL,
  title TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'planned',
  description TEXT,
  FOREIGN KEY (map_slug) REFERENCES article_maps(map_slug)
);

CREATE TABLE IF NOT EXISTS comparative_concepts (
  concept TEXT PRIMARY KEY,
  governance_question TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS source_types (
  priority INTEGER NOT NULL,
  source_type TEXT PRIMARY KEY,
  description TEXT NOT NULL
);
