# MY LEARNINGS FROM THIS PROJECT

1. There are generally 2 different types of authentication architecture used in application.
  - When there is only a single server managing data and frontend is responsible only for displaying data.<br/>
    In this case, we use a "SESSION ID" that is stored on the client and is sent back on every request.<br/>
    The server then validates the user using the SESSION ID.

  - In client-server architecture where frontend and backend both can be used for data manipulation and transmission, we use JWTs(JSON Web Tokens).<br/>
    Here, the server, after successful authentication by the client, sends back a JWT. This JWT is stored as a httpOnly cookie on the frontend, and is sent back on EVERY request.<br/>
  
  - The server need not lookup user credentials for authentication everytime the user sends back a request, because the token includes all that information inside itself.<br/>

> [!CAUTION]
> JWT only signs the token. It means the token is proof that the sender of the token is the client with whom the server is communicating. It DOES NOT encrypt data. All of its data can be changed to raw text by JWT decoding applications easily available on the internet. Hence it is not advisable to store sensitive information like passwords, access codes, etc, in the JWT.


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
      Page refresh / server throws 401 unauthorized error => Refresh token sent to the token refresh endpoint => get new access token => Append the access token and send it to a dedicated endpoint to fetch user details (typically `/profile/me`) => If everything works as expected, redirect back to the page user originally was; otherwise log out the user and redirect to home page.

3. Because this is a typescript project, It is very important to have types for every single variable in the project. This helps avoid compile time errors due to mismatch types.

4. I am using Nuxt UI forms using Zod Schema. It is important to have separate input and output schema types. This is because the input value of a form field being sent to the backend may not be the same as the one coming from the backend/database.


### MAJOR MILESTONE 1:
<ins>_Situation_</ins>:<br/> 
In the admin-side country listing page, I had to show the list of countries, along with 2 additional data: a particular country has how many subdivisions and how many cities.<br/><br/>For example: USA has 9 subdivisions and 0 cities; while India has 36 subdivisions and over 7000 cities, according to the dataset.
<br/><br/>Now, I only needed to show this count / number of subdivisions and cities... However, the original queryset I had written for this in the viewset, was joining every single table to calculate the problem.<br/><br/>So, in order to find count the subsivisions and cities for India, Postgres was first fetching the country India from the DB, then fetching its related subdivisions, then fetching its related cities, then performing join operations on them, then finally calculating the subdivision_count and city count.
This was my initial query:
```python
 queryset = Country.objects.annotate(subdivision_count=Count("subdivisions", distinct=True), city_count=Count("cities", distinct=True)).order_by("pk")
```

This resulted in a query execution time of 10,363.72ms or roughly 10 seocnds, along with temporary storage space of ~ 10GB, due to the intermediate joining tables being created, thereby resulting in an API response time of ~ 16 seconds.


<ins>_Task_</ins>:<br/> 
Originally, this issue was not immediately apprarent. But the API response time was a huge problem. I needed to urgently fix making the response time faster.


<ins>_Action_</ins>:<br/>
Initially, I began be inspecting the serializers and API responses and changing certain parameters in them, using python's `time` module to measure the time of execution... However, the results did not improve.
So, I suspected maybe the query was the problem.


So, I analyzed the query by using Django's `queryset.explain()` method. That revealed something interesting:
```
GroupAggregate  (cost=827.68..311182.76 rows=304 width=145) (actual time=264.484..8476.407 rows=252 loops=1)
  Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, count(DISTINCT subdivision.subdivision_id), count(DISTINCT city.city_id)
  Group Key: country.country_id
  ->  Incremental Sort  (cost=827.68..288762.94 rows=2988904 width=145) (actual time=263.803..6977.457 rows=6572931 loops=1)
        Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, subdivision.subdivision_id, city.city_id
        Sort Key: country.country_id, subdivision.subdivision_id
        Presorted Key: country.country_id
        Full-sort Groups: 214  Sort Method: quicksort  Average Memory: 34kB  Peak Memory: 34kB
        Pre-sorted Groups: 246  Sort Methods: quicksort, external merge  Average Memory: 71kB  Peak Memory: 2479kB  Average Disk: 111614kB  Peak Disk: 193584kB
        ->  Merge Left Join  (cost=0.72..53182.55 rows=2988904 width=145) (actual time=263.611..1743.471 rows=6572931 loops=1)
              Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, subdivision.subdivision_id, city.city_id
              Merge Cond: (country.country_id = city.country_id)
              ->  Merge Left Join  (cost=0.43..199.43 rows=3865 width=137) (actual time=263.577..268.676 rows=3889 loops=1)
                    Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, subdivision.subdivision_id
                    Merge Cond: (country.country_id = subdivision.country_id)
                    ->  Index Scan using country_pkey on public.country  (cost=0.15..24.54 rows=304 width=129) (actual time=0.029..0.270 rows=252 loops=1)
                          Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours
                    ->  Index Scan using subdivision_country_id_f8b64db3 on public.subdivision  (cost=0.28..125.82 rows=3865 width=16) (actual time=0.025..3.138 rows=3865 loops=1)
                          Output: subdivision.subdivision_id, subdivision.geoname_id, subdivision.code, subdivision.name, subdivision.ascii_name, subdivision.country_id
              ->  Materialize  (cost=0.29..8727.62 rows=235091 width=16) (actual time=0.021..413.900 rows=6572908 loops=1)
                    Output: city.city_id, city.geoname_id, city.name, city.ascii_name, city.latitude, city.longitude, city.population, city.timezone, city.feature_code, city.country_id, city.subdivision_id
                    ->  Index Scan using city_country_id_ec9de532 on public.city  (cost=0.29..8139.89 rows=235091 width=16) (actual time=0.018..93.651 rows=235091 loops=1)
                          Output: city.city_id, city.geoname_id, city.name, city.ascii_name, city.latitude, city.longitude, city.population, city.timezone, city.feature_code, city.country_id, city.subdivision_id
Planning Time: 2.050 ms
JIT:
  Functions: 17
  Options: Inlining false, Optimization false, Expressions true, Deforming true
  Timing: Generation 1.833 ms, Inlining 0.000 ms, Optimization 17.901 ms, Emission 245.625 ms, Total 265.359 ms
Execution Time: 10919.265 ms
```
Taking a look at this line:
```
->  Merge Left Join  (cost=0.72..53182.55 rows=2988904 width=145) (actual time=263.611..1743.471 rows=6572931 loops=1)

Pre-sorted Groups: 246  Sort Methods: quicksort, external merge  Average Memory: 71kB  Peak Memory: 2479kB  Average Disk: 111614kB  Peak Disk: 193584kB
```

This meant that Postgres was effectiuvely producing 6.5 million intermediate rows by joining 3 different tables, just for some simple counting operations. THere was no additional data required from those rows. Just the count. Moreover, in order to store this intermediate result, It was trying to use its internal memory, but since the result was too big (size = 10GB), it was offloading all that data into the disk.

We did not need all of that.


So, I <ins>Collaborated with AI and gave it the context</ins>: : My requirements, The problem I was facing, The result I wanted and the steps I had taken to solve it.
It analyzed and asked me my query. When I posted it, it was able to pinpoint the exact problem I was facing and the solution. It suggested me to use <ins>independent correlated subqueries</ins> to fetch only the count, and then append them to the Country instance, instead of performing joins. I read about subqueries and correlation and finally, changed by queryset to the following:

```python
  from django.db.models import OuterRef, Subquery, IntegerField

  queryset = Country.objects.annotate(subdivision_count=Count("subdivisions", distinct=True), city_count=Count("cities", distinct=True)).order_by("pk")

  subdivision_counts = (Subdivision.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total"))

  city_counts = (City.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total"))

  queryset = Country.objects.annotate(subdivision_count=Coalesce(Subquery(subdivision_counts, output_field=IntegerField()) 0, ), city_count=Coalesce((city_counts,output_field=IntegerField()),0,)).order_by("pk")
```

The equivalent postgres analysis using `queryset.explain()`:
```
Index Scan using country_pkey on public.country  (cost=0.15..17284.23 rows=304 width=145) (actual time=0.045..33.540 rows=252 loops=1)
  Output: country.country_id, country.geoname_id, country.iso2, country.iso3, country.iso_numeric, country.name, country.capital, country.continent, country.area_sq_km, country.population, country.tld, country.currency_code, country.currency_name, country.phone_prefix, country.languages, country.neighbours, COALESCE((SubPlan 1), '0'::bigint), COALESCE((SubPlan 2), '0'::bigint)
  SubPlan 1
    ->  GroupAggregate  (cost=0.28..9.35 rows=1 width=16) (actual time=0.003..0.003 rows=1 loops=252)
          Output: count(u0.subdivision_id), u0.country_id
          ->  Index Scan using subdivision_country_id_f8b64db3 on public.subdivision u0  (cost=0.28..9.29 rows=17 width=16) (actual time=0.001..0.003 rows=15 loops=252)
                Output: u0.subdivision_id, u0.geoname_id, u0.code, u0.name, u0.ascii_name, u0.country_id
                Index Cond: (u0.country_id = country.country_id)
  SubPlan 2
    ->  GroupAggregate  (cost=0.29..47.43 rows=1 width=16) (actual time=0.129..0.129 rows=1 loops=252)
          Output: count(u0_1.city_id), u0_1.country_id
          ->  Index Scan using city_country_id_ec9de532 on public.city u0_1  (cost=0.29..44.82 rows=1040 width=16) (actual time=0.002..0.086 rows=933 loops=252)
                Output: u0_1.city_id, u0_1.geoname_id, u0_1.name, u0_1.ascii_name, u0_1.latitude, u0_1.longitude, u0_1.population, u0_1.timezone, u0_1.feature_code, u0_1.country_id, u0_1.subdivision_id
                Index Cond: (u0_1.country_id = country.country_id)
Planning Time: 0.678 ms
Execution Time: 33.612 ms
```

This time, we do not find any table joins in the query. Everything is just being aggregated and postgres uses the id to fetch related records. Since there are no joins, this operation is performed only the same number of times as there are number of countries: 252.



<ins>_Result_</ins>:<br/>


| Metric | Before | After | Improvement |
| --- | --- | --- | --- |
| Database query | 10,363.72ms | 58.6 ms | 176.8% 
| API Response Time | 15.57s | 96 ms | 162%
| Additional Temporary storage used | ~ 100GB | 0 | 100%







### MAJOR MILESTONE 2:
<ins>_Situation_</ins>:<br/> 
Now that I knew about subqueries and coalescing, I just needed to apply it to all other applicable places. And Subdivision listing page on the admin-side was the perfect chance. I had to show the list of subdivisions, along with 2 additional data: the particular country a subdivision belonged to and how many cities it had.<br/><br/>For example: The subdivision Dubai, has 59 cities while its parent country is the UAE, according to the dataset.
<br/><br/>Now, As before, I only needed to show the count of cities it had, but I also needed to show the parent country it belonged to... So, I began working on it. The original queryset I had written for this in the viewset, was making subqueries to return the counts.<br/><br/>
This was my initial query:
```python
 cities_count = (City.objects.filter(subdivision_id=OuterRef("pk")).order_by().values("subdivision_id").annotate(total=Count("pk")).values("total"))

queryset = (Subdivision.objects.select_related("country").annotate(cities_count=Coalesce(Subquery(cities_count, output_field=IntegerField()),0)).order_by("pk"))
```


<ins>_Task_</ins>:<br/> 
This was already good enough, but since the number of records in subdivisions is more than that of countries and the number of records of cities is more than double that of subdivisions, I wanted to optimize it.


<ins>_Action_</ins>:<br/>
My current approach was making PostgreSQL search for related cities for every subdivisions and then return their count. But it also needed to find its parent country.During the "Count" function, it was taking into consideration both the subdivisions as well as cities. That was not required. As before, we did not need those details. Just the count. 


The equivalent postgres analysis using `queryset.explain()`:
```
Nested Loop  (cost=0.44..47945.51 rows=3865 width=184) (actual time=1.071..64.848 rows=3865 loops=1)
  Buffers: shared hit=54708 read=312
  ->  Index Scan using subdivision_pkey on subdivision  (cost=0.28..153.07 rows=3865 width=47) (actual time=0.617..2.040 rows=3865 loops=1)
        Buffers: shared hit=60 read=12
  ->  Memoize  (cost=0.16..0.18 rows=1 width=129) (actual time=0.000..0.000 rows=1 loops=3865)
        Cache Key: subdivision.country_id
        Cache Mode: logical
        Hits: 3637  Misses: 228  Evictions: 0  Overflows: 0  Memory Usage: 53kB
        Buffers: shared hit=456
        ->  Index Scan using country_pkey on country  (cost=0.15..0.17 rows=1 width=129) (actual time=0.001..0.001 rows=1 loops=228)
              Index Cond: (country_id = subdivision.country_id)
              Buffers: shared hit=456
  SubPlan 1
    ->  GroupAggregate  (cost=0.29..12.33 rows=1 width=16) (actual time=0.015..0.015 rows=1 loops=3865)
          Buffers: shared hit=54192 read=300
          ->  Index Scan using city_subdivision_id_4df56fe2 on city u0  (cost=0.29..12.08 rows=96 width=16) (actual time=0.002..0.012 rows=61 loops=3865)
                Index Cond: (subdivision_id = subdivision.subdivision_id)
                Buffers: shared hit=54192 read=300
Planning:
  Buffers: shared hit=430 read=3
Planning Time: 2.098 ms
Execution Time: 65.103 ms
```

Taking a look at this line:
`->  Index Scan using city_subdivision_id_4df56fe2 on city u0`



So, I <ins>Collaborated with AI and gave it the context</ins>: : My requirements, The problem I was facing, The result I wanted and the steps I had taken to solve it.
It analyzed and asked me my query. When I posted it, it was able to pinpoint the exact problem I was facing and the solution. It suggested me to use <ins>the entire record for the count instead of only the primary key</ins>, and then append it to the Subdivision instance. Following it, I changed by queryset to the following:

```python
  from django.db.models import OuterRef, Subquery, IntegerField

  queryset = Country.objects.annotate(subdivision_count=Count("subdivisions", distinct=True), city_count=Count("cities", distinct=True)).order_by("pk")

  subdivision_counts = (Subdivision.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total"))

  city_counts = (City.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total"))

  queryset = Country.objects.annotate(subdivision_count=Coalesce(Subquery(subdivision_counts, output_field=IntegerField()) 0, ), city_count=Coalesce((city_counts,output_field=IntegerField()),0,)).order_by("pk")
```


The equivalent postgres analysis using `queryset.explain()`:
```
 Nested Loop  (cost=0.44..24348.77 rows=3865 width=184) (actual time=0.064..28.451 rows=3865 loops=1)
  Buffers: shared hit=8281
  ->  Index Scan using subdivision_pkey on subdivision  (cost=0.28..153.07 rows=3865 width=47) (actual time=0.008..0.939 rows=3865 loops=1)
        Buffers: shared hit=72
  ->  Memoize  (cost=0.16..0.18 rows=1 width=129) (actual time=0.000..0.000 rows=1 loops=3865)
        Cache Key: subdivision.country_id
        Cache Mode: logical
        Hits: 3637  Misses: 228  Evictions: 0  Overflows: 0  Memory Usage: 53kB
        Buffers: shared hit=456
        ->  Index Scan using country_pkey on country  (cost=0.15..0.17 rows=1 width=129) (actual time=0.001..0.001 rows=1 loops=228)
              Index Cond: (country_id = subdivision.country_id)
              Buffers: shared hit=456
  SubPlan 1
    ->  GroupAggregate  (cost=0.29..6.22 rows=1 width=16) (actual time=0.006..0.006 rows=1 loops=3865)
          Buffers: shared hit=7753
          ->  Index Only Scan using city_subdivision_id_4df56fe2 on city u0  (cost=0.29..5.97 rows=96 width=8) (actual time=0.001..0.004 rows=61 loops=3865)
                Index Cond: (subdivision_id = subdivision.subdivision_id)
                Heap Fetches: 0
                Buffers: shared hit=7753
Planning:
  Buffers: shared hit=430
Planning Time: 0.892 ms
Execution Time: 28.623 ms
```


<ins>_Result_</ins>:<br/>


| Metric | Before | After | Improvement |
| --- | --- | --- | --- |
| Database query | 65.103ms | 28.623 ms | 58.7% 
| API Response Time | 150 ms | 61.7 ms | 41%

