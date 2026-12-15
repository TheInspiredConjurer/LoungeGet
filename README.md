# LounGet

> **Pre-Flight Perfect**

---

## 📝 Description

**LounGet** is your premier solution for managing access and amenities within luxury airline lounges. Designed to streamline operations and enhance the customer experience, LounGet provides a comprehensive platform for lounge staff and management.

It aims to offer robust functionalities such as:

- **Membership Management:** Effortlessly track and verify member status.
- **Real-time Occupancy Tracking:** Monitor lounge capacity instantly for better resource allocation.
- **Automated Guest Check-in:** Expedite the entry process with self-service or staff-assisted solutions.
- **Personalized Service Options:** Capture guest preferences to deliver tailored, high-end experiences.
- **Detailed Analytics Reporting:** Provide management with deep insights into operations, usage, and service performance.

## 🛠️ Tech Stack

LounGet is built using a modern, scalable architecture:

| Component       | Technology                          | Purpose                                                                                                  |
| --------------- | ---------------------------------   | ------------------------------------------------------------------------------------------------------   |
| **Frontend**     | **Nuxt** (Vue 3, TypeScript)       | Frontend application applications.                                                                       |
| **Backend/API**  | **Django REST Framework** (Python) | A flexible toolkit for building robust, secure, and maintainable Web APIs.                               |
| **State Management**  | **Pinia** (JavaScript)        | Client-side state management                                                                             |
| **Database**     | **PostgreSQL**                     | Persistent relational data                                                                               |
| **File Storage** | **AWS S3**                         | Scalable object storage for all static assets and user-uploaded content.                                 |

## 📁 Project Structure

The repository contains two independently maintained applications: a Nuxt frontend and a Django backend.

```
📦 LounGet/
├── .env.example
├── .gitignore
├── Design Decisions.md
├── Learnings.md
├── LoungeGet_Backend/
│   ├── accounts/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── management/
│   │   │   ├── __init__.py
│   │   │   └── commands/
│   │   │       ├── __init__.py
│   │   │       └── create_loungegetadminsuperuser.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── airlines/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── airport/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── amenity/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── audit_log/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   ├── 0001_initial.py
│   │   │   ├── 0002_rename_modelid_auditlog_entity_id_and_more.py
│   │   │   ├── 0003_alter_auditlog_entity_type.py
│   │   │   ├── 0004_alter_auditlog_action_type.py
│   │   │   ├── 0005_alter_auditlog_action_type.py
│   │   │   ├── 0006_alter_auditlog_actor_email.py
│   │   │   ├── 0007_alter_auditlog_action_type.py
│   │   │   ├── 0008_alter_auditlog_entity_id.py
│   │   │   └── 0009_alter_auditlog_options.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── blogs/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── comment/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── data/
│   │   ├── airport.sql
│   │   ├── city.sql
│   │   ├── country.sql
│   │   └── subdivision.sql
│   ├── lounge/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── loungeget_admin/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── LoungeGet_BackEnd/
│   │   ├── __init__.py
│   │   ├── asgi.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── loungegetmedia/
│   │   └── 01a1c480-15af-7086-a2e3-c20170e11b7d/
│   │       └── profile_picture/
│   │           └── profilepciture1.png
│   ├── manage.py
│   ├── pyproject.toml
│   ├── reference/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── management/
│   │   │   ├── __init__.py
│   │   │   └── commands/
│   │   │       ├── __init__.py
│   │   │       └── import_reference_data.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   ├── 0001_initial.py
│   │   │   └── 0002_alter_city_subdivision.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── requirements.txt
│   ├── reviews/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── stats/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── terminal/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── utils/
│   │   ├── auditlogger.py
│   │   ├── loungegetfiltersbackend.py
│   │   └── loungegetpagination.py
│   └── uv.lock
├── LoungeGet_FrontEnd/
│   ├── app/
│   │   ├── app.config.ts
│   │   ├── app.vue
│   │   ├── assets/
│   │   │   ├── css/
│   │   │   │   └── main.css
│   │   │   └── logo.svg
│   │   ├── components/
│   │   │   ├── about/
│   │   │   │   ├── AboutHero.vue
│   │   │   │   ├── aboutus.vue
│   │   │   │   ├── FinalCTA.vue
│   │   │   │   ├── NumbersThatMatter.vue
│   │   │   │   ├── OurPhilosophy.vue
│   │   │   │   ├── OurVision.vue
│   │   │   │   ├── WhatLounGetOffers.vue
│   │   │   │   ├── WhoWeAre.vue
│   │   │   │   └── WhyBuildLounGet.vue
│   │   │   ├── admin/
│   │   │   │   ├── 4CardsSideBySide.vue
│   │   │   │   ├── AdminFooter.vue
│   │   │   │   ├── AdminHeader.vue
│   │   │   │   ├── AdminSidebar.vue
│   │   │   │   ├── AmenitiesInsights.vue
│   │   │   │   ├── ContentAndBlogPerformance.vue
│   │   │   │   ├── Dashboard.vue
│   │   │   │   ├── GrowthAndStatsChart.vue
│   │   │   │   ├── LoungeAndAirportPerformance.vue
│   │   │   │   ├── ReviewsModerationAndPerformance.vue
│   │   │   │   └── SidebarItem.vue
│   │   │   ├── airport/
│   │   │   │   ├── airports.vue
│   │   │   │   ├── AirportsCard.vue
│   │   │   │   ├── AirportSearch.vue
│   │   │   │   ├── AirportsHero.vue
│   │   │   │   ├── AirportUpdates.vue
│   │   │   │   ├── MostPopularAirports.vue
│   │   │   │   ├── PopularAirportsList.vue
│   │   │   │   ├── RecentlyAddedAirports.vue
│   │   │   │   ├── search/
│   │   │   │   │   ├── CTA.vue
│   │   │   │   │   └── SearchBox.vue
│   │   │   │   └── TrendingAirports.vue
│   │   │   ├── amenity/
│   │   │   │   ├── amenities.vue
│   │   │   │   ├── AmenityCategoriesCard.vue
│   │   │   │   ├── AmenityCategoryGrid.vue
│   │   │   │   ├── AmenityFeatureSpotlight.vue
│   │   │   │   ├── AmenityHero.vue
│   │   │   │   ├── AmenityIconsGuide.vue
│   │   │   │   ├── FinalCTA.vue
│   │   │   │   └── FindLoungesWithAmenities.vue
│   │   │   ├── authentication/
│   │   │   │   ├── Login.vue
│   │   │   │   ├── Logout.vue
│   │   │   │   ├── Register.vue
│   │   │   │   └── ResetPassword.vue
│   │   │   ├── blog/
│   │   │   │   ├── blogs.vue
│   │   │   │   ├── BlogSidebar.vue
│   │   │   │   ├── CommunityStories.vue
│   │   │   │   ├── EditorsPicks.vue
│   │   │   │   ├── FinalCTA.vue
│   │   │   │   ├── FromOurAirportAndLounges.vue
│   │   │   │   ├── HeroSection.vue
│   │   │   │   ├── StackedBlogCards.vue
│   │   │   │   ├── TopicsGrid.vue
│   │   │   │   └── TrendingReads.vue
│   │   │   ├── editor/
│   │   │   │   ├── BaseEditor.client.vue
│   │   │   │   ├── BlogEditor.vue
│   │   │   │   └── EditorToolbar.vue
│   │   │   ├── Footer.vue
│   │   │   ├── Header.vue
│   │   │   ├── home/
│   │   │   │   ├── BusinessStats.vue
│   │   │   │   ├── CircleProgress.vue
│   │   │   │   ├── CTA.vue
│   │   │   │   ├── HeroSection.vue
│   │   │   │   ├── SearchBar.vue
│   │   │   │   └── Testimonials.vue
│   │   │   ├── lounge/
│   │   │   │   ├── FeaturedLounges.vue
│   │   │   │   ├── LoungeCard.vue
│   │   │   │   ├── LoungeHero.vue
│   │   │   │   ├── Lounges.vue
│   │   │   │   └── LoungeSearchBarAndResultsGrid.vue
│   │   │   ├── modals/
│   │   │   │   ├── ConfirmationModal.vue
│   │   │   │   ├── PendingModal.vue
│   │   │   │   └── ProfileEditModal.client.vue
│   │   │   ├── review/
│   │   │   │   ├── CoommunityPicks.vue
│   │   │   │   ├── FinalCTA.vue
│   │   │   │   ├── QuickReviewSearch.vue
│   │   │   │   ├── Reviews.vue
│   │   │   │   ├── ReviewsCard.vue
│   │   │   │   ├── ReviewsHero.vue
│   │   │   │   ├── ReviewSidebar.vue
│   │   │   │   ├── ReviewStats.vue
│   │   │   │   ├── StackedReviewCards.vue
│   │   │   │   ├── TopRatedLounges.vue
│   │   │   │   └── TrendingReviews.vue
│   │   │   ├── skeletons/
│   │   │   │   ├── AdminBottomBarPaginationPerPageLoadingSkeleton.vue
│   │   │   │   ├── AdminTableLoadingSkeleton.vue
│   │   │   │   ├── HomeSearchBarSkeleton.vue
│   │   │   │   ├── IndividualEntityLoading.vue
│   │   │   │   └── loading.html
│   │   │   └── user_profile/
│   │   │       ├── ProfileEdit.vue
│   │   │       └── ProfileHome.vue
│   │   ├── composables/
│   │   │   ├── useAPI.ts
│   │   │   ├── useAuthInitialization.ts
│   │   │   ├── useBreadCrumb.ts
│   │   │   ├── useClientSideFetch.ts
│   │   │   └── useFormattedDate.ts
│   │   ├── error.vue
│   │   ├── layouts/
│   │   │   ├── admin-facing.vue
│   │   │   ├── client-facing.vue
│   │   │   └── default.vue
│   │   ├── middleware/
│   │   │   └── auth-guard-middleware.global.ts
│   │   ├── pages/
│   │   │   ├── (admin)/
│   │   │   │   └── admin/
│   │   │   │       ├── airports/
│   │   │   │       │   ├── add-or-edit.vue
│   │   │   │       │   └── index.vue
│   │   │   │       ├── amenities/
│   │   │   │       │   ├── add-or-edit.vue
│   │   │   │       │   └── index.vue
│   │   │   │       ├── auditlogs/
│   │   │   │       │   └── index.vue
│   │   │   │       ├── blogs/
│   │   │   │       │   ├── add-or-edit.vue
│   │   │   │       │   ├── index.vue
│   │   │   │       │   └── moderation-queue.vue
│   │   │   │       ├── dashboard.vue
│   │   │   │       ├── logout.vue
│   │   │   │       ├── lounges/
│   │   │   │       │   ├── add-or-edit.vue
│   │   │   │       │   └── index.vue
│   │   │   │       ├── reference/
│   │   │   │       │   ├── cities/
│   │   │   │       │   │   ├── add-or-edit.vue
│   │   │   │       │   │   └── index.vue
│   │   │   │       │   ├── countries/
│   │   │   │       │   │   ├── add-or-edit.vue
│   │   │   │       │   │   └── index.vue
│   │   │   │       │   └── subdivisions/
│   │   │   │       │       ├── add-or-edit.vue
│   │   │   │       │       └── index.vue
│   │   │   │       ├── reviews/
│   │   │   │       │   ├── index.vue
│   │   │   │       │   └── moderation-queue.vue
│   │   │   │       ├── roles/
│   │   │   │       │   ├── add-or-edit.vue
│   │   │   │       │   ├── index.vue
│   │   │   │       │   └── role-info.vue
│   │   │   │       ├── settings.vue
│   │   │   │       ├── terminals/
│   │   │   │       │   ├── add-or-edit.vue
│   │   │   │       │   └── index.vue
│   │   │   │       └── users/
│   │   │   │           ├── [uuid].vue
│   │   │   │           ├── index.vue
│   │   │   │           ├── invite.vue
│   │   │   │           ├── moderation-queue.vue
│   │   │   │           └── user-improvement.vue
│   │   │   └── (client-facing)/
│   │   │       ├── about.vue
│   │   │       ├── airlines/
│   │   │       │   └── index.vue
│   │   │       ├── airports/
│   │   │       │   ├── index.vue
│   │   │       │   └── search.vue
│   │   │       ├── amenities.vue
│   │   │       ├── blogs.vue
│   │   │       ├── index.vue
│   │   │       ├── login.vue
│   │   │       ├── logout.vue
│   │   │       ├── lounges.vue
│   │   │       ├── password-reset.vue
│   │   │       ├── profile/
│   │   │       │   └── [uuid]/
│   │   │       │       ├── edit.vue
│   │   │       │       └── index.vue
│   │   │       ├── register.vue
│   │   │       └── reviews.vue
│   │   ├── plugins/
│   │   │   ├── 01.apiFetch.ts
│   │   │   └── 02.auth.client.ts
│   │   ├── stores/
│   │   │   └── LoungetStore.ts
│   │   ├── types/
│   │   │   ├── airport.ts
│   │   │   ├── amenity.ts
│   │   │   ├── auditlogs.ts
│   │   │   ├── auth.ts
│   │   │   ├── blog.ts
│   │   │   ├── comment.ts
│   │   │   ├── common.ts
│   │   │   ├── lounge.ts
│   │   │   ├── profile.ts
│   │   │   ├── reference.ts
│   │   │   ├── store.ts
│   │   │   └── user.ts
│   │   └── utils/
│   │       ├── EditorImageUploadExtension.ts
│   │       ├── EditorImageUploadNode.vue
│   │       ├── EditorLinkPopover.vue
│   │       └── FlagEmojiForCountryISOCodeAndVersaConverterUtils.ts
│   ├── data/
│   │   ├── country_Isoalpha2code_map.ts
│   │   └── dummy-data.ts
│   ├── eslint.config.mjs
│   ├── nuxt.config.ts
│   ├── package-lock.json
│   ├── package.json
│   ├── public/
│   │   ├── amenities-hero.jpg
│   │   ├── apple_store.svg
│   │   ├── default-user-profile-dark.png
│   │   ├── default-user-profile.png
│   │   ├── favicon.ico
│   │   ├── figma_logo.svg
│   │   ├── hero-lounges.jpeg
│   │   ├── logo.svg
│   │   ├── onlyplane.png
│   │   ├── placeholder_lounges/
│   │   │   ├── lounge-1.jpg
│   │   │   ├── lounge-2.jpg
│   │   │   └── lounge-3.jpg
│   │   ├── placeholder_testimonials/
│   │   │   ├── user-1.jpg
│   │   │   ├── user-2.jpeg
│   │   │   ├── user-3.jpg
│   │   │   └── user-4.jpg
│   │   ├── robots.txt
│   │   └── shopify_logo.svg
│   ├── README.md
│   ├── tsconfig.json
│   ├── User-Profile-page-mobile.png
│   └── User-Profile-page.png
└── README.md

```

## 🛢 Database Schema
## Database Schema

LounGet uses PostgreSQL to manage its relational data.

The database includes entities for:

- User accounts and profiles
- Countries, subdivisions, and cities
- Airports, terminals, and lounges
- Amenities
- Blog posts, categories, and comments
- Comment moderation and audit logging

See the [Database Schema](./Database%20Schema.md)
for the complete ER diagram.


## :brain: Documentation
- [Design Decisions](./Design%20Decisions.md) — Architectural decisions and technology choices.
- [Learnings](./Learnings.md) — Technical concepts and lessons learned during development.
- [Database Schema](./docs/database-schema.md) — Database entities and relationships.
