# MY LEARNINGS FROM THIS PROJECT

1. There are generally 2 different types of authentication architecture used in applications.
  - *__Session-based authentication__*<br/>
      - Here, the server maintains the state (authentication details) and sends an identifier (often called "SESSION_ID") to the client
      - Client stores the identifier.
      - Server validates the session identifier against its session store.

  - *__Token-based authentication__*<br/>
      - Here, the server doesn't maintain any state and instead, issues a signed token for the client.
      - Client stores the token and sends it on every subsequent request to the server.
      - Server validates the token's signature and claims.
  
  - The server need not lookup user credentials for authentication everytime the user sends back a request, because the token includes all that information inside itself.  However, it may still require database lookups for authorization, token revocation, etc.
      
 *__Rendering vs. Authentication (Two Separate Decisions):__*<br/>
 - Server-Side Rendering (SSR) vs. Client-Side Rendering (CSR) determines where UI pages are rendered. SSR reduces client compute and improves SEO at the cost of higher server CPU/memory load; CSR offloads rendering to the browser at the cost of initial load and SEO trade-offs.
 - Session-Based vs. Token-Based Auth determines how user identity is verified across requests. Traditional server-rendered apps typically pair session IDs (stored in HttpOnly cookies) with a server-side session store. Decoupled client-server APIs often use short-lived JWT access tokens paired with refresh tokens—sent either via HttpOnly cookies or an Authorization: Bearer <token> header (in this project, I used Authorization headers for access tokens and a database-backed refresh/revocation flow).

> [!CAUTION]
> JWT only signs the token. It means the token is proof that the sender of the token was issued by a trusted issuer and hasn't been modified or tampered with. It DOES NOT encrypt data. All of its data can be changed to raw text by JWT decoding applications easily available on the internet. Hence it is not advisable to store sensitive information like passwords, access codes, etc, in the JWT.


2. We need to be able to send the access_token in every request to the server to enable validation. Usually, it can be done by embedding the token in cookies or headers. Whichever one we choose, we need to make sure it is sent to the server on every request. 
  - In this case, I chose the header way. So I add a `Authorization: Bearer token` to all my outgoing requests (except some endpoints)...

  - The way to do this was to override the Nuxt's provided `$fetch` utility.

  - $fetch is the simplest way to make a request in Nuxt. However, it only works on the client-side. For requests that support SSR (Server-Side Rendering), Nuxt has a composable called `useFetch` that facilitates this.

  - However, both of them are default implementations, hence I need to customize both of them to embed the auth header in their requests. This is done using the `$fetch.create()` utility function. After that has been implemented, we use the `createUseFetch()` utility function to create a composable, that will perform all our SSR calls.

  - Because this is a client-server app, there can be 3 cases of data loss:
    a. The user is browsing normally and the access token expires.
    b. The user is browsing normally and refreshes the page. This leads to another request being made to the server.
    c. The user hard-refreshes the page. In this case also, another request is being made to the server.
  
    - The request flow for all of these situations works exactly in the same manner:
      Page refresh / server throws 401 unauthorized error => Refresh token sent to the token refresh endpoint => get new access token => Append the access token and send it to a dedicated endpoint to fetch user details (typically `/profile/me`) => If everything works as expected, redirect back to the page user originally was on; otherwise log out the user and redirect to home page.

3. Because this is a typescript project, It is very important to have types for every single variable in the project. This helps avoid compile time errors due to mismatched types.

4. I am using Nuxt UI forms using Zod Schema. It is important to have separate input and output schema types. This is because the input value of a form field being sent to the backend may not be the same as the one coming from the backend/database.There might be transformations we need to do between the data being sent. For example, we maybe receiving the country as an object, but need to send only the country id back.

5. Similar to forms, I found it much useful to separate serializers that perform safe and non-safe operations, analogous to HTTP methods. "Safe" operations do not change the data in any way, and are simply responsible for reading it. Obviously, "Unsafe" operations can potentially change data; such as creating a new instance, updating or deleting existing instances. Thus every model's data that I wanted to serializer and deserialize had 2 serializers. A ReadSerializer/ListSerializer and a CreateUpdateSerializer. The ReadSerializer/ListSerializer, as the name suggests, simply reads the data or lists it. Since it is safe, all fields of the serializer were set to `read_only=True`. This ensures that even if someone tries to send new data via that serializer, it will simply be ignored. Similarly, the CreateUpdateSerializer is used to create new instances or update existing instances. This gives me flexibility, because now my operations are not tied to the view. I can make as many serializers as I want and expose or restrict as many fields as I want. Moreover, since the serializers come with their own validation, there is less risk of exposing unwanted data to the client.

6. Viewsets and Routers are an amazing combination provided by DRF. Instead of writing repetitive code for every single feature (just like I did in the `accounts` module related to authentication and user identity), all I did was customize specific portions of the viewset to fit my needs (such as adding additional routes, which were not provided by the ModelViewSet via `@action`, Overriding the serializer to change the shape in which responses were sent back, etc.) and bind the viewset to the router, and the rest just fell into place. I used it in the `reference` app.


7. Another great concept is pagination. Pagination divides the dataset into small chunks and only allows a set chunk at a time to be operated upon. This is a huge advantage for my project, because I have huge number of records; over 200 countries, over 3500 subdivisions and nearly 250,000 cities. If I provide the user that entire data everytime, when they are simply requesting one or a few of the, every time; they will get overwhelmed and the database will also be under tremendous pressure. So, pagination helps it. However, I do not need it when creating a new subdivision or city for example, because at that time, I need the entire list of countries and subdivisions.


### MAJOR MILESTONE 1:
<ins>_Situation_</ins>:<br/> 
In the admin-side country listing page, I had to show the list of countries, along with 2 additional data: a particular country has how many subdivisions and how many cities.<br/><br/>For example: USA has 9 subdivisions and 0 cities; while India has 36 subdivisions and over 7000 cities, according to the dataset.
<br/><br/>Now, I only needed to show this count / number of subdivisions and cities... However, the original queryset I had written for this in the viewset, was joining every single table, generating intermediate rows, sorting them and then counting them.<br/><br/>For example, in order to find the count of subdivisions and cities for India, Postgres was first fetching the country India from the DB, then fetching its related subdivisions, then fetching its related cities, then performing join operations on them, then sorting the rows, then finally calculating the subdivisioncount and city count.

This was my initial query:
```python
 queryset = Country.objects.annotate(subdivision_count=Count("subdivisions", distinct=True), city_count=Count("cities", distinct=True)).order_by("pk")
```

This resulted in a query execution time of 64,244.919ms or roughly 64 seconds, along with temporary storage space of ~ 111MB, due to the intermediate joining tables being created, thereby resulting in an API response time of ~ 64 seconds.


<ins>_Task_</ins>:<br/> 
Originally, this issue was not immediately apparent. But the API response time was unacceptable. I needed to urgently fix making the response time faster.


<ins>_Action_</ins>:<br/>
Initially, I began by inspecting the serializers and API responses and changing certain parameters in them, using python's `time` module to measure the time of execution... However, the results did not improve.
So, I suspected maybe the query was the problem.


I analyzed the query by using Django's `queryset.query()` as well as `queryset.explain()` method. That revealed something interesting:
```sql
SELECT 
    "country"."country_id",
    "country"."geoname_id",
    "country"."iso2",
    "country"."iso3",
    "country"."iso_numeric",
    "country"."name",
    "country"."capital",
    "country"."continent",
    "country"."area_sq_km",
    "country"."population",
    "country"."tld",
    "country"."currency_code",
    "country"."currency_name",
    "country"."phone_prefix",
    "country"."languages",
    "country"."neighbours",
  COUNT(DISTINCT "subdivision"."subdivision_id") AS "subdivision_count",
  COUNT(DISTINCT "city"."city_id") AS "city_count"
  
  FROM
    "country"
  LEFT OUTER JOIN
    "subdivision"
    ON
    ("country"."country_id" = "subdivision"."country_id")
  LEFT OUTER JOIN
    "city"
    ON
    ("country"."country_id" = "city"."country_id")
    GROUP BY
    "country"."country_id"
    ORDER BY "country"."country_id" ASC
```

```
GroupAggregate  (cost=827.68..311182.76 rows=304 width=145) (actual time=21.249..63946.043 rows=252 loops=1)
  Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, count(DISTINCT subdivision.subdivision_id), count(DISTINCT city.city_id)
  Group Key: country.country_id
  ->  Incremental Sort  (cost=827.68..288762.94 rows=2988904 width=145) (actual time=15.250..52845.858 rows=6572931 loops=1)
        Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, subdivision.subdivision_id, city.city_id
        Sort Key: country.country_id, subdivision.subdivision_id
        Presorted Key: country.country_id
        Full-sort Groups: 214  Sort Method: quicksort  Average Memory: 34kB  Peak Memory: 34kB
        Pre-sorted Groups: 246  Sort Methods: quicksort, external merge  Average Memory: 71kB  Peak Memory: 2479kB  Average Disk: 111614kB  Peak Disk: 193584kB
        ->  Merge Left Join  (cost=0.72..53182.55 rows=2988904 width=145) (actual time=14.310..29888.213 rows=6572931 loops=1)
              Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, subdivision.subdivision_id, city.city_id
              Merge Cond: (country.country_id = city.country_id)
              ->  Merge Left Join  (cost=0.43..199.43 rows=3865 width=137) (actual time=14.279..36.268 rows=3889 loops=1)
                    Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, subdivision.subdivision_id
                    Merge Cond: (country.country_id = subdivision.country_id)
                    ->  Index Scan using country_pkey on public.country  (cost=0.15..24.54 rows=304 width=129) (actual time=0.029..0.595 rows=252 loops=1)
                          Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours
                    ->  Index Scan using subdivision_country_id_f8b64db3 on public.subdivision  (cost=0.28..125.82 rows=3865 width=16) (actual time=0.030..8.238 rows=3865 loops=1)
                          Output: subdivision.subdivision_id, subdivision.geoname_id, subdivision.code, subdivision.name, subdivision.ascii_name, subdivision.country_id
              ->  Materialize  (cost=0.29..8727.62 rows=235091 width=16) (actual time=0.013..10216.354 rows=6572908 loops=1)
                    Output: city.city_id, city.geoname_id, city.name, city.ascii_name, city.latitude, city.longitude, city.population, city.timezone, city.feature_code, city.country_id, city.subdivision_id
                    ->  Index Scan using city_country_id_ec9de532 on public.city  (cost=0.29..8139.89 rows=235091 width=16) (actual time=0.008..375.221 rows=235091 loops=1)
                          Output: city.city_id, city.geoname_id, city.name, city.ascii_name, city.latitude, city.longitude, city.population, city.timezone, city.feature_code, city.country_id, city.subdivision_id
Planning Time: 0.781 ms
JIT:
  Functions: 17
  Options: Inlining false, Optimization false, Expressions true, Deforming true
  Timing: Generation 1.147 ms, Inlining 0.000 ms, Optimization 1.286 ms, Emission 12.942 ms, Total 15.375 ms
Execution Time: 63962.354 ms
```

Notice these two lines:  
`LEFT OUTER JOIN "subdivision" ON ("country"."country_id" = "subdivision"."country_id")`

`LEFT OUTER JOIN "city" ON ("country"."country_id" = "city"."country_id")`

Taking a look at this line:
```
->  Merge Left Join  (cost=0.72..53182.55 rows=2988904 width=145) (actual time=14.310..29888.213 rows=6572931 loops=1)

Pre-sorted Groups: 246  Sort Methods: quicksort, external merge  Average Memory: 71kB  Peak Memory: 2479kB  Average Disk: 111614kB  Peak Disk: 193584kB
```

This meant that Postgres was effectively producing 6.5 million intermediate rows by joining 3 different tables (country, subdivision and city), just for some simple counting operations. There was no additional data required from those rows. Just the count. Moreover, in order to store this intermediate result, It was trying to use its internal memory, but since the result was too big (size ~ 193MB), it was offloading all that data into the disk.

193MB seems like a small number, but in this case, it is a huge disadvantage. Because this data is stored on the disk, Postgres has to repeatedly ask the SSD for the data, rather than directly accessing it through the RAM, which is much faster. This results in slower read speeds. Because my application is read-heavy, we cannot afford this.

Moreover, I only need 'how many' subdivisions and cities are present for a certain country; not 'what' are they or what data they contain. But, Postgres was doing all that extra work of joining, and then effectively throwing away ~6.5 million rows' data, just to tell me that there are 6.5 million rows in total.


A simple analogy for this:
Assume I have 5 books, each having 10 chapters. You ask me how many total chapters are there in the books. I, who has a small piece of paper start flipping through every single page, and note down the number every time a new chapter comes up. So, I flip through the first 10 pages, come across Chapter 1, note "1", then continue on. At some point, the small piece of paper is filled with numbers and I am not every halfway through the books. So, I borrow your notebook and continue through my search.
At the end, I have flipped over 400 pages, just to tell you there are 50 chapters, and I have also wasted writing down numbers on 3 pages of your notebook.

You don't need that. You simply need the number / count of chapters.


So, I collaborated with AI and gave it the context: My requirements, The problem I was facing, The result I wanted and the steps I had taken so far to solve it.
It analyzed and asked me my query. When I posted it, it was able to pinpoint the exact problem I was facing and the solution. It suggested me to use <ins>independent correlated subqueries</ins> to fetch only the count, and then append them to the Country instance, instead of performing joins. I read about subqueries and correlation and finally, changed by queryset to the following:

```python
  from django.db.models import OuterRef, Subquery, IntegerField

  subdivision_counts = Subdivision.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total")

  city_counts = City.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total")

  queryset = Country.objects.annotate(subdivision_count=Coalesce(Subquery(subdivision_counts, output_field=IntegerField()), 0),city_count=Coalesce(Subquery(city_counts, output_field=IntegerField()), 0)).order_by("pk")
```

The equivalent query:
```sql
  SELECT
    "country"."country_id",
    "country"."geoname_id",
    "country"."iso2",
    "country"."iso3",
    "country"."iso_numeric",
    "country"."name",
    "country"."capital",
    "country"."continent",
    "country"."area_sq_km",
    "country"."population",
    "country"."tld",
    "country"."currency_code",
    "country"."currency_name",
    "country"."phone_prefix",
    "country"."languages",
    "country"."neighbours",
    COALESCE(
      (
        SELECT
          COUNT(U0."subdivision_id") AS "total"
        FROM "subdivision" U0
        WHERE
          U0."country_id" = ("country"."country_id")
        GROUP BY
          U0."country_id"
      ), 0) AS "subdivision_count"
      ,
      COALESCE(
        (
          SELECT
            COUNT(U0."city_id") AS "total"
          FROM "city" U0
          WHERE
            U0."country_id" = ("country"."country_id")
          GROUP BY
            U0."country_id"
        ), 0) AS "city_count"
  FROM "country"
  ORDER BY "country"."country_id" ASC 
```
The equivalent postgres analysis using `queryset.explain()`:
```
Index Scan using country_pkey on public.country  (cost=0.15..17284.23 rows=304 width=145) (actual time=0.166..738.340 rows=252 loops=1)
  Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, COALESCE((SubPlan 1), '0'::bigint), COALESCE((SubPlan 2), '0'::bigint)
  SubPlan 1
    ->  GroupAggregate  (cost=0.28..9.35 rows=1 width=16) (actual time=0.054..0.055 rows=1 loops=252)
          Output: count(u0.subdivision_id), u0.country_id
          ->  Index Scan using subdivision_country_id_f8b64db3 on public.subdivision u0  (cost=0.28..9.29 rows=17 width=16) (actual time=0.003..0.027 rows=15 loops=252)
                Output: u0.subdivision_id, u0.geoname_id, u0.code, u0.name, u0.ascii_name, u0.country_id
                Index Cond: (u0.country_id = country.country_id)
  SubPlan 2
    ->  GroupAggregate  (cost=0.29..47.43 rows=1 width=16) (actual time=2.864..2.866 rows=1 loops=252)
          Output: count(u0_1.city_id), u0_1.country_id
          ->  Index Scan using city_country_id_ec9de532 on public.city u0_1  (cost=0.29..44.82 rows=1040 width=16) (actual time=0.004..1.462 rows=933 loops=252)
                Output: u0_1.city_id, u0_1.geoname_id, u0_1.name, u0_1.ascii_name, u0_1.latitude, u0_1.longitude, u0_1.population, u0_1.timezone, u0_1.feature_code, u0_1.country_id, u0_1.subdivision_id
                Index Cond: (u0_1.country_id = country.country_id)
Planning Time: 0.784 ms
Execution Time: 738.791 ms
```

This time, we do not find any table joins in the query. There is no `JOIN` keyword found in the query, and no `Left Join` found in the analysis. Everything is just being aggregated and postgres uses the id to fetch related records. Since there are no joins, this correlation operation is performed exactly once for every country. And we have 252 countries. Hence, total number of operations: 252.

An important thing to note is that, using correlated subqueries does not necessarily always make it faster than joins. In this particular situation, correlated subqueries worked because the field used for lookups was already the primary key, which is indexed by default. If we correlated non-primary key fields, the costs may vary and potentially be worse than joins.

Notice this line:
`COALESCE((SELECT COUNT(U0."subdivision_id") AS "total" FROM "subdivision" U0 WHERE U0."country_id" = ("country"."country_id") GROUP BY U0."country_id") , 0) AS "subdivision_count"`

`COALESCE` is a function in SQL that returns the value of the expression passed into it, or Zero, if the expression evaluates to no value. The important part is the expression that is passed into it:
`(SELECT COUNT(U0."subdivision_id") AS "total" FROM "subdivision" U0 WHERE U0."country_id" = ("country"."country_id") GROUP BY U0."country_id") , 0) AS "subdivision_count"`

This tells PostgreSQL to simply count all the records in the subdivision table where the Subdivision's parent country's ID matches the current country id. So, for country with country ID 1, Postgres is to simply return the number of subdivisions where the subdivision's parent country ID is 1. 

No need to calculate anything else, such as the name of the subdivision, the geoname ID of it, etc. Simply return the count.

This means that since we have exactly 252 countries, we would search the subdivision table exactly 252 times; once for each country; find its subdivision count and return it.

This also means there is no need for joining any tables, which is why there is no `LEFT JOIN` or anything else in the query.

Moreover, noticing these two lines:  
`Index Scan using subdivision_country_id_f8b64db3`
`Index Scan using city_country_id_ec9de532 on public.city u0_1`

It tells us that the coalescing search is even more faster because Postgres is using indexes.

The equivalent analogy of this is that, just like before, if you ask me the total number of chapters in all the 5 books; instead of flipping every page, I simply look at the index / table of contents in each book, count the total number of chapters, sum it up and tell you the total. No extra notebook pages, no pens. etc. required.


<ins>_Results_</ins>:<br/>


| Metric | Before | After | Improvement |
| --- | --- | --- | --- |
| Database query | 63962.354 ms | 738.791 ms | 86.57× faster (98.84% reduction)
| API Response Time | 64.69s | 765 ms | 84.56× faster (98.82% reduction)
| Intermediate Rows | 6.5 million | 0 | Eliminated
| Temporary Storage used | 193MB | 0 | Eliminated




  


### MAJOR MILESTONE 2:
<ins>_Situation_</ins>:<br/> 
Now that I knew about subqueries and coalescing, I just needed to apply it to all other applicable places. And Subdivision listing page on the admin-side was the perfect chance. I had to show the list of subdivisions, along with 2 additional data: the particular country a subdivision belonged to and how many cities it had.<br/><br/>For example: The subdivision Dubai, has 59 cities while its parent country is the UAE, according to the dataset.





<ins>_Task_</ins>:<br/> 
Now, As before, I only needed to show the count of cities it had, but I also needed to show the parent country it belonged to... So, I began working on it. The original queryset I had written for this in the viewset, was making subqueries to return the counts.<br/><br/>
This was my initial query:
```python
cities_count = (City.objects.filter(subdivision_id=OuterRef("pk")).order_by().values("subdivision_id").annotate(total=Count("pk")).values("total"))

queryset = (Subdivision.objects.select_related("country").annotate(cities_count=Coalesce(Subquery(cities_count, output_field=IntegerField()),0)).order_by("pk"))
```
Notice this part: `.annotate(total=Count("pk"))`

This tells PostgreSQL to use the field "pk" while counting records. But this field does not exist on the index. Hence

A simple analogy for this:
Just like before, assume I have 5 books, each having 10 chapters. Every book has an index/table of contents, but the index only contains chapter names. Something like:-
```
- (Name of chapter 1)
- (Name of chapter 2)
- (Name of chapter 3)
```
Now, assume every chapter has a small, one-line summary written at the beginning of the chapter. However, these summaries are NOT included in the index.
Something like:
```
Ch 1: Coding
*How we talk with computers*
```
Imagine you ask me: How many chapters have a summary?

Even though I have the index, I cannot answer this simply by counting the entries in the index. I need to visit each individual chapter to check whether it has a summary.

This is the equivalent to COUNT(pk) in our case. The index doesn't contain the primary key, so PostgreSQL needs to visit the actual table rows to retrieve it.

Now, imagine the one-line summaries were also included in the index, right below their respective chapter names. Something like:
```
- (Name of chapter 1)
    - (summary of Ch 1)
- (Name of chapter 2)
    - (summary of Ch 2)
- (Name of chapter 3)
    - (summary of Ch 3)
```

Now if you ask me the same question, I no longer need to visit the individual chapters. I can get the answer directly from the index.
This is equivalent to an Index Only Scan.

Similarly, if you simply ask me about how many chapters are there?, I can answer that by counting the entries in the index itself. I don't need to visit the actual chapters.

This is equivalent to COUNT(*).

My original subquery count was already optimized enough, but since the number of records in subdivisions is more than that of countries and the number of records of cities is more than double that of subdivisions, I wanted to test if I could optimize it further.




<ins>_Action_</ins>:<br/>
My current approach was making PostgreSQL search for related cities for every subdivisions and then return their count. But it also needed to find its parent country.During the "Count" function, it was querying using `pk` on the subdivision table . And that.. was not present in the index.


This was my initial query:
```python
cities_count = (City.objects.filter(subdivision_id=OuterRef("pk")).order_by().values("subdivision_id").annotate(total=Count("pk")).values("total"))
queryset = (Subdivision.objects.select_related("country").annotate(cities_count=Coalesce(Subquery(cities_count, output_field=IntegerField()),0,)).order_by("pk"))
```


The equivalent SQL:
```sql
SELECT 
  "subdivision"."subdivision_id",
  "subdivision"."geoname_id",
  "subdivision"."country_id",
  "subdivision"."code",
  "subdivision"."name",
  "subdivision"."ascii_name",
  COALESCE(
    (
      SELECT COUNT(U0."city_id") AS "total"
      FROM
        "city" U0
      WHERE
        U0."subdivision_id" = ("subdivision"."subdivision_id")
      GROUP BY
        U0."subdivision_id"
    ), 0) AS "cities_count",
    "country"."country_id",
    "country"."geoname_id",
    "country"."iso2",
    "country"."iso3",
    "country"."iso_numeric",
    "country"."name",
    "country"."capital",
    "country"."continent",
    "country"."area_sq_km",
    "country"."population",
    "country"."tld",
    "country"."currency_code",
    "country"."currency_name",
    "country"."phone_prefix",
    "country"."languages",
    "country"."neighbours"
    FROM
      "subdivision"
    INNER JOIN "country"
      ON ("subdivision"."country_id" = "country"."country_id")
    ORDER BY "subdivision"."subdivision_id" ASC
```


The equivalent postgres analysis using `queryset.explain()`:
```
Nested Loop  (cost=0.44..47945.51 rows=3865 width=184) (actual time=0.078..816.426 rows=3865 loops=1)
  Buffers: shared hit=55020
  ->  Index Scan using subdivision_pkey on subdivision  (cost=0.28..153.07 rows=3865 width=47) (actual time=0.025..6.527 rows=3865 loops=1)
        Buffers: shared hit=72
  ->  Memoize  (cost=0.16..0.18 rows=1 width=129) (actual time=0.002..0.002 rows=1 loops=3865)
        Cache Key: subdivision.country_id
        Cache Mode: logical
        Hits: 3637  Misses: 228  Evictions: 0  Overflows: 0  Memory Usage: 53kB
        Buffers: shared hit=456
        ->  Index Scan using country_pkey on country  (cost=0.15..0.17 rows=1 width=129) (actual time=0.003..0.003 rows=1 loops=228)
              Index Cond: (country_id = subdivision.country_id)
              Buffers: shared hit=456
  SubPlan 1
    ->  GroupAggregate  (cost=0.29..12.33 rows=1 width=16) (actual time=0.198..0.200 rows=1 loops=3865)
          Buffers: shared hit=54492
          ->  Index Scan using city_subdivision_id_4df56fe2 on city u0  (cost=0.29..12.08 rows=96 width=16) (actual time=0.003..0.102 rows=61 loops=3865)
                Index Cond: (subdivision_id = subdivision.subdivision_id)
                Buffers: shared hit=54492
Planning:
  Buffers: shared hit=433
Planning Time: 0.931 ms
Execution Time: 822.133 ms
```

Taking a look at this line:
`->  Index Scan using city_subdivision_id_4df56fe2 on city u0`
This is equivalent of `COUNT(pk)` discussed above.


so...
`.annotate(total=Count("pk"))` resembled something like:
```sql
SELECT COUNT(city_id) FROM city WHERE subdivision_id = 10;
```

However, we had our indexes on `subdivision_id` in the city table, not `city_id. So, something like:
```sql
CREATE INDEX city_subdivision_id ON city(subdivision_id);
```

So what did Postgres do? It searched the entire city index where `subdivision_id` was 10, then searched for the respective records, then visited the heap to fetch the relevant records.

That's 1 unnecessary traversal. I saw a potential opportunity for optimization.


So, I <ins>Collaborated with AI and gave it the context</ins>: : My requirements, The problem I was facing, The result I wanted and the steps I had taken to solve it.
I asked if we could optimize it using `COUNT(*)`. It analyzed and asked me to experiment on it. When I posted the results, it was able to tell me that my optimization worked. Following it, I changed by queryset to the following:

```python
  from django.db.models import OuterRef, Subquery, IntegerField

  cities_count = (City.objects.filter(subdivision_id=OuterRef("pk")).order_by().values("subdivision_id").annotate(total=Count("*")).values("total"))
  queryset = (Subdivision.objects.select_related("country").annotate(cities_count=Coalesce(Subquery(cities_count, output_field=IntegerField()),0)).order_by("pk"))
```

I changed exactly ONE word in the entire query:

from `annotate(total=Count("pk"))` to `annotate(total=Count("*"))`.


The equivalent SQL:
```sql
SELECT
  "subdivision"."subdivision_id",
  "subdivision"."geoname_id",
  "subdivision"."country_id",
  "subdivision"."code",
  "subdivision"."name",
  "subdivision"."ascii_name",
  COALESCE(
    (
      SELECT COUNT(*) AS "total"
      FROM
        "city" U0
      WHERE
        U0."subdivision_id" = ("subdivision"."subdivision_id")
      GROUP BY
        U0."subdivision_id"
    ), 0) AS "cities_count",
    "country"."country_id",
    "country"."geoname_id",
    "country"."iso2",
    "country"."iso3",
    "country"."iso_numeric",
    "country"."name",
    "country"."capital",
    "country"."continent",
    "country"."area_sq_km",
    "country"."population",
    "country"."tld",
    "country"."currency_code",
    "country"."currency_name",
    "country"."phone_prefix",
    "country"."languages",
    "country"."neighbours"
    FROM
      "subdivision"
    INNER JOIN "country"
      ON ("subdivision"."country_id" = "country"."country_id")
    ORDER BY "subdivision"."subdivision_id" ASC
```

The equivalent postgres analysis using `queryset.explain()`:
```
Nested Loop  (cost=0.44..24348.77 rows=3865 width=184) (actual time=0.074..764.758 rows=3865 loops=1)
  Buffers: shared hit=8281
  ->  Index Scan using subdivision_pkey on subdivision  (cost=0.28..153.07 rows=3865 width=47) (actual time=0.014..6.686 rows=3865 loops=1)
        Buffers: shared hit=72
  ->  Memoize  (cost=0.16..0.18 rows=1 width=129) (actual time=0.002..0.002 rows=1 loops=3865)
        Cache Key: subdivision.country_id
        Cache Mode: logical
        Hits: 3637  Misses: 228  Evictions: 0  Overflows: 0  Memory Usage: 53kB
        Buffers: shared hit=456
        ->  Index Scan using country_pkey on country  (cost=0.15..0.17 rows=1 width=129) (actual time=0.003..0.003 rows=1 loops=228)
              Index Cond: (country_id = subdivision.country_id)
              Buffers: shared hit=456
  SubPlan 1
    ->  GroupAggregate  (cost=0.29..6.22 rows=1 width=16) (actual time=0.185..0.186 rows=1 loops=3865)
          Buffers: shared hit=7753
          ->  Index Only Scan using city_subdivision_id_4df56fe2 on city u0  (cost=0.29..5.97 rows=96 width=8) (actual time=0.002..0.091 rows=61 loops=3865)
                Index Cond: (subdivision_id = subdivision.subdivision_id)
                Heap Fetches: 0
                Buffers: shared hit=7753
Planning:
  Buffers: shared hit=430
Planning Time: 0.899 ms
Execution Time: 770.456 ms
```

Taking a look at this line:<br/>
`->  Index Only Scan using city_subdivision_id_4df56fe2 on city u0`
This is equivalent of `COUNT(*)` discussed above.


so...
`.annotate(total=Count("*"))` resembled something like:
```sql
SELECT COUNT(*) FROM city WHERE subdivision_id = 10;
```

We need to understand why exactly changing from `COUNT(pk)` to `COUNT(*)` enabled an index-only scan.
In PostgreSQL, `COUNT(column)` must verify that column is `NOT NULL` for every matching row, whereas `COUNT(*)` counts all matching rows directly without evaluating any column value. Even though `city_id` is the primary key (and its tuple identifier points to the heap), switching to `Count("*")` allowed the planner to satisfy the query purely from the `city_subdivision_id` B-tree index and the table's visibility map—without visiting the heap at all.

As a result, PostgreSQL switched from an `Index Scan (54,492 shared buffer hits)` to an `Index Only Scan with Heap Fetches: 0 (7,753 shared buffer hits)`, reading the answer directly from the index and visibility map rather than fetching heap pages.

Therefore, it did not need to visit the heap again to find matching rows. It was able to find the information in the index itself.

Therefore, `heap fetches: 0`


<ins>_Result_</ins>:<br/>


| Metric | Before (Count("pk")) | After (Count("*")) | Improvement |
| --- | --- | --- | --- |
| City subquery buffer hits | 54,492 | 7,753 | 7.03× fewer (85.77% reduction)
| Total shared buffer hits |	55,020 |	8,281 | 6.64× fewer (84.95% reduction)
| Scan Strategy | Index Scan | Index Only Scan | Improved (Heap access avoided)
| Heap fetches | Required | 0 | Eliminated
| Total query execution time | 822.133 ms | 770.456 ms | 1.067× faster (6.28% reduction)

