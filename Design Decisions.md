# DESIGN DECISIONS FOR THIS PROJECT

### A list of reasons of why I chose the below mentioned tech stack for my project.

1. Why a full-stack framework like Nuxt and not a Single-Page Application like Vue?
  - Nuxt being a full-stack framework provides many features out-of-the-box, for which had to use additional libraries or packages in Vue. For example, SEO optimization, file-based routing, dynamic rendering modes, Auto-imports, etc.
  - With Vue, I would need to select, configure, and integrate these tools myself. Nuxt provides a cohesive framework with these capabilities built in.

2. Why specifically Nuxt and not Next?
  - Because this project was originally in vue, then was migrated to Nuxt. I want to keep that decision intact.
  - Migrating to Next means essentially rewriting the entire application in Next, while keeping every single feature intact. That is a waste of my time and energy for absolutely zero returns.
  - It helps me learn and get comfortable with Nuxt.


3. Why not use Nuxt as both Backend and Frontend?
  - Having separate backend and frontend means both can be developed, deployed and scaled independently, if required.
  - DRF was already present when I started it.

4. Why DRF?
  - Django is already a solid framework. However, Django REST Framework (DRF), true to its name, supercharges Django by adding abstractions like Serializers, Viewsets, Routers, etc. which helps in fast development of REST APIs.
  - This project was originally in DRF, so I want to keep it intact.
  - It helps me learn DRF better.

5. Why PostgreSQL?
  - This project originally used PostgreSQL, so I want to keep it intact.
  - It is the most popular database, so support is readily available.
  - It gets the job done, and I have no compelling reason to switch to something else.

6. Why Redis?
  - I suspect my application is going to be read-heavy. Users are likely going to be searching lots of airports, countries, cities, subdivisions, terminals, etc. However, adding a new entity or changing existing entities is extremely rare. Hence, it makes sense to use caching to reduce latency and improve response times.
  - Redis also stores data in memory, allowing for very fast data access, making it well-suited for caching.
  - It also has seamless integration with Django and DRF.






### A list of consequences I have to deal with due to my afore-mentioned choices:
1. Maintaining two separate applications introduces additional development, deployment, and operational complexity.

2. Application-specific SQL, database features, and integrations may make migrating to another database more difficult.

3. Maintaining Redis introduces additional infrastructure, monitoring, and cache consistency concerns.

4. SSR and hybrid rendering introduce additional runtime, deployment, and caching considerations.