CREATE VIEW IF NOT EXISTS article_roadmap AS
SELECT
  article_maps.map_title,
  planned_articles.part,
  planned_articles.sequence,
  planned_articles.title,
  planned_articles.status,
  planned_articles.description
FROM planned_articles
JOIN article_maps ON article_maps.map_slug = planned_articles.map_slug
ORDER BY planned_articles.sequence;
