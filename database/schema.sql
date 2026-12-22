-- =====================================================================
-- IT Career Match — PostgreSQL 16 Relational Schema (13 tables, 3NF)
-- Synchronized with database/database.py, scripts/migrate_schema.py,
-- and scripts/migrate_schema_fixes.py
-- =====================================================================

-- 1. users
CREATE TABLE IF NOT EXISTS users (
    user_id       SERIAL PRIMARY KEY,
    email         TEXT UNIQUE NOT NULL,
    password      TEXT,
    password_hash TEXT NOT NULL,
    role          TEXT NOT NULL DEFAULT 'student'
                  CONSTRAINT chk_users_role CHECK (role IN ('student', 'admin')),
    is_verified   BOOLEAN NOT NULL DEFAULT FALSE,
    otp_code      TEXT,
    otp_expires   TIMESTAMP WITHOUT TIME ZONE,
    last_login    TIMESTAMP WITHOUT TIME ZONE,
    created_at    TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

-- 2. student_profiles
CREATE TABLE IF NOT EXISTS student_profiles (
    profile_id      SERIAL PRIMARY KEY,
    user_id         INTEGER UNIQUE NOT NULL
                    REFERENCES users(user_id) ON DELETE CASCADE,
    full_name       TEXT,
    date_of_birth   TEXT,
    phone           TEXT,
    address         TEXT,
    university      TEXT,
    major           TEXT,
    graduation_year INTEGER,
    gpa             REAL,
    linkedin        TEXT,
    github          TEXT,
    portfolio       TEXT,
    bio             TEXT,
    avatar          TEXT,
    created_at      TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    updated_at      TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- 3. cvs
CREATE TABLE IF NOT EXISTS cvs (
    cv_id            SERIAL PRIMARY KEY,
    user_id          INTEGER NOT NULL
                     REFERENCES users(user_id) ON DELETE CASCADE,
    filename         TEXT NOT NULL,
    filepath         TEXT,
    raw_text         TEXT,
    extracted_text   TEXT,
    extracted_skills TEXT,
    created_at       TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

-- 4. skills
CREATE TABLE IF NOT EXISTS skills (
    skill_id   SERIAL PRIMARY KEY,
    skill_name TEXT NOT NULL CONSTRAINT uq_skills_skill_name UNIQUE,
    category   TEXT
);

-- 5. student_skills
CREATE TABLE IF NOT EXISTS student_skills (
    user_id     INTEGER NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    skill_id    INTEGER NOT NULL REFERENCES skills(skill_id) ON DELETE CASCADE,
    proficiency REAL,
    PRIMARY KEY (user_id, skill_id)
);

-- 6. jobs
CREATE TABLE IF NOT EXISTS jobs (
    job_id       SERIAL PRIMARY KEY,
    title        TEXT NOT NULL,
    company      TEXT NOT NULL,
    location     TEXT,
    category     TEXT,
    experience   TEXT,
    job_type     TEXT
                 CONSTRAINT chk_jobs_job_type
                 CHECK (job_type IN ('Full-time', 'Part-time', 'Internship', 'Contract', 'Remote')),
    level        TEXT
                 CONSTRAINT chk_jobs_level
                 CHECK (level IN ('Intern', 'Fresher', 'Junior', 'Mid', 'Senior', 'Lead', 'Manager')),
    salary_min   INTEGER,
    salary_max   INTEGER,
    description  TEXT,
    requirements TEXT,
    benefits     TEXT,
    status       TEXT NOT NULL DEFAULT 'active'
                 CONSTRAINT chk_jobs_status CHECK (status IN ('active', 'inactive')),
    created_at   TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at   TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    CONSTRAINT chk_jobs_salary CHECK (salary_min >= 0 AND salary_max >= salary_min)
);

-- 7. job_skills
CREATE TABLE IF NOT EXISTS job_skills (
    job_id           INTEGER NOT NULL REFERENCES jobs(job_id) ON DELETE CASCADE,
    skill_id         INTEGER NOT NULL REFERENCES skills(skill_id) ON DELETE CASCADE,
    importance_level TEXT DEFAULT 'required',
    PRIMARY KEY (job_id, skill_id)
);

-- 8. recommendations
CREATE TABLE IF NOT EXISTS recommendations (
    id           SERIAL PRIMARY KEY,
    user_id      INTEGER NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    job_id       INTEGER NOT NULL REFERENCES jobs(job_id) ON DELETE CASCADE,
    match_score  REAL,
    skill_match  REAL,
    career_match BOOLEAN,
    reason       TEXT,
    created_at   TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

-- 9. favourites
CREATE TABLE IF NOT EXISTS favourites (
    user_id    INTEGER NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    job_id     INTEGER NOT NULL REFERENCES jobs(job_id) ON DELETE CASCADE,
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    PRIMARY KEY (user_id, job_id)
);

-- 10. applications
CREATE TABLE IF NOT EXISTS applications (
    application_id SERIAL PRIMARY KEY,
    user_id        INTEGER NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    job_id         INTEGER NOT NULL REFERENCES jobs(job_id) ON DELETE CASCADE,
    cv_id          INTEGER REFERENCES cvs(cv_id) ON DELETE SET NULL,
    status         TEXT NOT NULL DEFAULT 'pending'
                   CONSTRAINT chk_applications_status
                   CHECK (status IN ('pending', 'accepted', 'rejected', 'withdrawn')),
    applied_at     TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at     TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- 11. chat_history
CREATE TABLE IF NOT EXISTS chat_history (
    id         SERIAL PRIMARY KEY,
    user_id    INTEGER NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    sender     TEXT NOT NULL,
    message    TEXT NOT NULL,
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT NOW()
);

-- 12. user_preferences
CREATE TABLE IF NOT EXISTS user_preferences (
    id                 SERIAL PRIMARY KEY,
    user_id            INTEGER UNIQUE NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    salary_min         INTEGER,
    salary_max         INTEGER,
    preferred_location TEXT
);

-- 13. settings
CREATE TABLE IF NOT EXISTS settings (
    key         TEXT PRIMARY KEY,
    value       TEXT,
    description TEXT
);

-- =====================================================================
-- Performance Indexes
-- =====================================================================
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_users_role ON users(role);
CREATE INDEX IF NOT EXISTS idx_profiles_major ON student_profiles(major);
CREATE INDEX IF NOT EXISTS idx_cvs_user_id ON cvs(user_id);
CREATE INDEX IF NOT EXISTS idx_cvs_created_at ON cvs(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_jobs_status ON jobs(status);
CREATE INDEX IF NOT EXISTS idx_jobs_category ON jobs(category);
CREATE INDEX IF NOT EXISTS idx_jobs_location ON jobs(location);
CREATE INDEX IF NOT EXISTS idx_jobs_job_type ON jobs(job_type);
CREATE INDEX IF NOT EXISTS idx_jobs_experience ON jobs(experience);
CREATE INDEX IF NOT EXISTS idx_jobs_level ON jobs(level);
CREATE INDEX IF NOT EXISTS idx_jobs_salary_min ON jobs(salary_min);
CREATE INDEX IF NOT EXISTS idx_jobs_salary_max ON jobs(salary_max);
CREATE INDEX IF NOT EXISTS idx_jobs_created_at ON jobs(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_jobs_status_category ON jobs(status, category);
CREATE INDEX IF NOT EXISTS idx_skills_skill_name ON skills(skill_name);
CREATE INDEX IF NOT EXISTS idx_student_skills_user ON student_skills(user_id);
CREATE INDEX IF NOT EXISTS idx_student_skills_skill ON student_skills(skill_id);
CREATE INDEX IF NOT EXISTS idx_job_skills_job ON job_skills(job_id);
CREATE INDEX IF NOT EXISTS idx_job_skills_skill ON job_skills(skill_id);
CREATE INDEX IF NOT EXISTS idx_recommendations_user ON recommendations(user_id);
CREATE INDEX IF NOT EXISTS idx_recommendations_job ON recommendations(job_id);
CREATE INDEX IF NOT EXISTS idx_recommendations_user_score ON recommendations(user_id, match_score DESC);
CREATE UNIQUE INDEX IF NOT EXISTS idx_recommendations_user_job ON recommendations(user_id, job_id);
CREATE INDEX IF NOT EXISTS idx_favourites_user ON favourites(user_id);
CREATE INDEX IF NOT EXISTS idx_favourites_job ON favourites(job_id);
CREATE INDEX IF NOT EXISTS idx_applications_user ON applications(user_id);
CREATE INDEX IF NOT EXISTS idx_applications_job ON applications(job_id);
CREATE INDEX IF NOT EXISTS idx_applications_user_status ON applications(user_id, status);
