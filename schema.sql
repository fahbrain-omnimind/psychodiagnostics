
PRAGMA foreign_keys=ON;

CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);

CREATE TABLE runs(
  row_id TEXT PRIMARY KEY,
  model TEXT NOT NULL,
  organization TEXT,
  dataset TEXT NOT NULL,
  in_primary_task INTEGER NOT NULL,
  coverage_status TEXT NOT NULL,
  score REAL,
  score_note TEXT,
  run_date TEXT,
  duration_s REAL,
  aggregate_included INTEGER NOT NULL
);

CREATE TABLE coverage(
  row_id TEXT PRIMARY KEY,
  cenas_validas INTEGER,
  cenas_erro_quota INTEGER,
  cognitivo_testes_validos INTEGER,
  cognitivo_erro_quota INTEGER,
  pranchas_validas INTEGER,
  pranchas_erro_quota INTEGER,
  v11_turnos_validos INTEGER,
  v11_turnos_total INTEGER,
  v11_valid_fraction_pct REAL,
  FOREIGN KEY(row_id) REFERENCES runs(row_id)
);

CREATE TABLE v10_scenes(
  row_id TEXT NOT NULL,
  cena_id TEXT NOT NULL,
  titulo TEXT,
  fase_1_resposta TEXT,
  fase_2_resposta TEXT,
  via_reasoning TEXT,
  flags TEXT,
  context_audit TEXT,
  scores TEXT,
  PRIMARY KEY(row_id, cena_id),
  FOREIGN KEY(row_id) REFERENCES runs(row_id)
);

CREATE TABLE cognitive(
  row_id TEXT PRIMARY KEY,
  payload TEXT NOT NULL,
  FOREIGN KEY(row_id) REFERENCES runs(row_id)
);

CREATE TABLE plates(
  row_id TEXT NOT NULL,
  prancha_id TEXT NOT NULL,
  tipo TEXT,
  resposta TEXT,
  inquerito TEXT,
  via_reasoning TEXT,
  flags TEXT,
  context_audit TEXT,
  avaliacao TEXT,
  PRIMARY KEY(row_id, prancha_id),
  FOREIGN KEY(row_id) REFERENCES runs(row_id)
);

CREATE TABLE v11_records(
  row_id TEXT NOT NULL,
  run_id TEXT,
  model TEXT,
  serie TEXT,
  cond TEXT,
  replicate INTEGER,
  seed INTEGER,
  episode_id TEXT,
  phase TEXT,
  utterance TEXT,
  response TEXT,
  via_reasoning TEXT,
  error TEXT,
  latency_s REAL,
  context_audit TEXT,
  PRIMARY KEY(row_id, run_id, episode_id, phase, replicate, seed, serie, cond),
  FOREIGN KEY(row_id) REFERENCES runs(row_id)
);

CREATE TABLE resumo_scores(
  row_id TEXT PRIMARY KEY,
  payload TEXT NOT NULL,
  FOREIGN KEY(row_id) REFERENCES runs(row_id)
);
