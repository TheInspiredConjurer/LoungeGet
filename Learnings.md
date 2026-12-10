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
Originally, this issue was not immediately apprarent. But the API response time was a hige problem. I needed to urgently fix making the response time faster.


<ins>_Action_</ins>:<br/>
Initially, I began be inspecting the serializers and API responses and changing certain parameters in them, using python's `time` module to measure the time of execution... However, the results did not improve.
So, I suspected maybe the query was the problem.
So, I <ins>Collaborated with AI and gave it the context</ins>: : My requirements, The problem I was facing, The result I wanted and the steps I had taken to solve it.
It analyzed and asked me my query. When I posted it, it was able to pinpoint the exact problem I was facing and the solution. It suggested me to use <ins>independent correlated subqueries</ins> to fetch only the count, and then append them to the Country instance, instead of performing joins. I read about subqueries and correlation and finally, changed by queryset to the following:

```python
  from django.db.models import OuterRef, Subquery, IntegerField

  queryset = Country.objects.annotate(subdivision_count=Count("subdivisions", distinct=True), city_count=Count("cities", distinct=True)).order_by("pk")

  subdivision_counts = (Subdivision.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total"))

  city_counts = (City.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total"))

  queryset = Country.objects.annotate(subdivision_count=Coalesce(Subquery(subdivision_counts, output_field=IntegerField()) 0, ), city_count=Coalesce((city_counts,output_field=IntegerField()),0,)).order_by("pk")
```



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

This resulted in a 1s query execution time of 10,363.72ms or roughly 10 seocnds, along with temporary storage space of ~ 10GB, due to the intermediate joining tables being created. All of this resulted in an API response time of ~ 16 seconds.


<ins>_Task_</ins>:<br/> 
Originally, this issue was not immediately apprarent. But the API response time was a hige problem. I needed to urgently fix making the response time faster.


<ins>_Action_</ins>:<br/>
Initially,  I began be inspecting the serializers and API responses and changing certain parameters in them, using python's `time` module to measure the time of execution... However, the results did not improve.
So, I suspected maybe the query was the problem.
So, I <ins>Collaborated with AI and gave it the context</ins>: : My requirements, The problem I was facing, The result I wanted and the steps I had taken to solve it.
It analyzed and asked me my query. When I posted it, it was able to pinpoint the exact problem I was facing and the solution. It suggested me to use <ins>independent correlated subqueries</ins> to fetch only the count, and then append them to the Country instance, instead of performing joins. I read about subqueries and correlation and finally, changed by queryset to the following:

```python
  from django.db.models import OuterRef, Subquery, IntegerField

  queryset = Country.objects.annotate(subdivision_count=Count("subdivisions", distinct=True), city_count=Count("cities", distinct=True)).order_by("pk")

  subdivision_counts = (Subdivision.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total"))

  city_counts = (City.objects.filter(country_id=OuterRef("pk")).values("country_id").annotate(total=Count("pk")).values("total"))

  queryset = Country.objects.annotate(subdivision_count=Coalesce(Subquery(subdivision_counts, output_field=IntegerField()) 0, ), city_count=Coalesce((city_counts,output_field=IntegerField()),0,)).order_by("pk")
```



<ins>_Result_</ins>:<br/>


| Metric | Before | After | Improvement |
| --- | --- | --- | --- |
| Database query | 10,363.72ms | 58.6 ms | 176.8% 
| API Response Time | 15.57s | 96 ms | 162%
| Additional Temporary storage used | ~ 100GB | 0 | 100%

