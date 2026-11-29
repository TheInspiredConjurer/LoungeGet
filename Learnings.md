# MY LEARNINGS FROM THIS PROJECT

1. There are generally 2 different types of authentication architecture used in application.
  - When there is only a single server managing data and frontend is responsible only for displaying data.<br/>
    In this case, we use a "SESSION ID" that is stored on the client and is sent back on every request.<br/>
    The server then validates the user using the SESSION ID.

  - In client-server architecture where frontend and backend both can be used for data manipulation and transmission, we use JWTs(JSON Web Tokens).<br/>
    Here, the server, after successful authentication by the client, sends back a JWT. This JWT is stored as a httpOnly cookie on the frontend, and is sent back on EVERY request.<br/>
  
  - The server need not lookup user credentials for authentication everytime the user sends back a request, because the token includes all that information inside itself.<br/>

  - > [!CAUTION]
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

  - Because this is a typescript project, It is very important to have types for every single variable in the project. This helps avoid compile time errors due to mismatch types.

  - I am using Nuxt Ui forms using Zod Schema. It is important to have separate input and output schema types. This is because the input value of a form field being sent to the backend may not be the same as the one coming from the backend/database.
