# Scientist Portfolio — PRD

## Original Problem Statement
"I want to build my professional website for my assistant scientist portfolio."

## User Choices (verbatim)
- Field: Interdisciplinary — Biomedical Engineering / Bioelectronics / Neuroengineering / Materials Science / Computational Biology / Systems Biology / Device Physics
- Sections: About/Bio, Research/Projects, Publications, CV/Experience, Laboratory information, Contact Form, Blog/News
- Contact form: Display email + social links only (no email integration)
- Visual style: Elegant academic, designer's choice
- CMS: Admin dashboard to edit content (JWT auth)

## Architecture
- Backend: FastAPI + Motor (MongoDB), bcrypt + PyJWT auth
- Frontend: React (CRA + craco), Tailwind CSS, Shadcn UI primitives (Tabs, Select, Sonner)
- Design system: Cormorant Garamond + IBM Plex Sans + JetBrains Mono. Bone-white / ink / burgundy / copper palette. Editorial "modern science museum" aesthetic.
- Routes under `/api/...`. Frontend uses `REACT_APP_BACKEND_URL`. Mongo via `MONGO_URL` + `DB_NAME`.

## Implemented (Dec 2025)
- Public site
  - Home (asymmetric hero, areas-of-inquiry strip, bento research grid, recent publications)
  - About (portrait + bio + interests)
  - Research (filterable bento grid with tag chips)
  - Publications (editorial index with year + topic Select filters, DOI/PDF links)
  - CV (education / experience / awards / skills, timeline)
  - Lab (description, equipment list, members grid, collaborators)
  - Journal (post list + post detail page)
  - Contact (email card + socials, no form submission)
- Admin
  - JWT login (cookies + Bearer header), seeded admin
  - Dashboard tabs: Profile, Research, Publications, CV, Lab, Posts — full CRUD
- Backend
  - Self-seeds demo content on startup (profile, research, publications, CV, lab, posts, admin user)
  - Public GETs + auth-protected mutations
  - Validated by pytest (23/23 passing)

## Core Requirements (static)
- Visually distinctive editorial portfolio
- All sections editable from admin
- No 3rd-party email integration
- Single admin user

## Test Credentials
- Admin: `admin@portfolio.com` / `ScientistAdmin2025!`

## Backlog (P0/P1/P2)
- P1: User to replace seeded "Aria Chen" content with their actual name, bio, portrait, publications, CV
- P1: Allow CV PDF upload + public download
- P1: Image upload (currently URL-only)
- P2: Markdown rendering in journal post body
- P2: Google Scholar BibTeX import for publications
- P2: SEO meta tags + OG image per page
- P2: Rich text editor in admin (TipTap)
- P2: RSS feed for journal
