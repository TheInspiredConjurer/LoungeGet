# DESIGN DECISIONS FOR THIS PROJECT


1. Why Nuxt?
  - Because this project was originally in vue, then was migrated to Nuxt. I want to keep that decision intact.
  - It helps me learn and get comfortable with Nuxt.

2. Why DRF?
  - This project was originally in DRF, so I want to keep it intact.
  - It helps me learn DRF better.

3. Why PostgreSQL?
  - It is the most popular database, so support is readily available.
  - It just... works.

4. Why Redis?
  - Most popular option for caching.
  - Also has seamless integration with Django and DRF.

5. Why not use Nuxt as both Backend and Frontend?
  - DRF was already present when I started it.
  - It is much better to separate responsibilities. I feel like, despite Nuxt being a full-stack framework, Backend and Frontend should have different responsibilities.