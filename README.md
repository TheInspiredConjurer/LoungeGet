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

| Component        | Technology                         | Description                                                                                             |
| :--------------- | :--------------------------------- | :------------------------------------------------------------------------------------------------------ |
| **Frontend**     | **NuxtJS** (Vue.js)                | A powerful framework for building fast, server-rendered, and scalable web applications.                 |
| **Backend/API**  | **Django REST Framework** (Python) | A flexible toolkit for building robust, secure, and maintainable Web APIs.                              |
| **Database**     | **PostgreSQL**                     | A powerful, open-source object-relational database system known for reliability and feature robustness. |
| **File Storage** | **AWS S3**                         | Scalable object storage for all static assets and user-uploaded content.                                |

## 📁 Project Structure

The project will follow a standard monorepo-style structure, separating the frontend and backend applications:

```
📦 LounGet
├─ Front-end
│  └─ app
└─ Back-end
   └─ app
```

## 🛢 Database Schema

The project will follow the following schema:

```mermaid
---
title: LOUNGGET E-R DIAGRAM
---

erDiagram

    USER 1--1 PROFILE : has
    USER 1+--1+ GROUPS : has
    COUNTRY 1--0+ SUBDIVISION : "can have"
    SUBDIVISION 1..0+ CITY : "can have"
    COUNTRY 1--0+ CITY : "can have"
    AIRPORT 1--0+ TERMINAL : has
    TERMINAL 1--0+ LOUNGE : has
    LOUNGE 0+--0+ AMENITY : provides
    AIRPORT 1--0+ AIRPORT_IMAGES : has
    LOUNGE 1--0+ LOUNGE_IMAGES : has
    TERMINAL 1--0+ TERMINAL_IMAGES : has
    AMENITY 1--0+ AMENITY_IMAGES : has
    PROFILE 1--0+ BLOG_POST : makes
    BLOG_POST 1--1+ COMMENT : has
    BLOG_POST 0+--0+ BLOG_CATEGORY : belongs_to
    BLOG_POST 1--0+ BLOG_POST_IMAGE : has
    COMMENT 1--1+ COMMENT : replies_to
    COMMENT 1--1+ COMMENT_FLAG : flagged_by
    COMMENT 1--1 COMMENT_MODERATION : moderated_by

    PROFILE 1--0+ COMMENT : writes
    PROFILE 1--1+ COMMENT_FLAG : flags
    PROFILE 1--1+ COMMENT_MODERATION : moderates

    USER 1--0+ PASSWORD_RESET_TOKEN : requests

    USER {
        uuidv7 user_id
        varchar email
        boolean is_email_verified
        boolean is_active
        boolean is_staff
        timestamp last_login "with time zone (provided by django)"
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    PROFILE {
        uuidv7 profile_id
        uuidv7 user_id
        varchar first_name
        varchar middle_name
        varchar last_name
        varchar profile_picture
        varchar about
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    GROUPS {
        smallint group_id
        varchar name "USER / ADMIN"
    }

    PASSWORD_RESET_TOKEN {
        uuidv7 password_reset_token_id
        uuidv7 user_id
        varchar token_hash
        timestamp expires_at "with time zone"
        timestamp used_at "nullable"
        timestamp created_at "with time zone"
        timestamp used_at "nullable"
        timestamp expires_at "with time zone"
        timestamp used_at "nullable"
        timestamp created_at "with time zone"
        timestamp revoked_at "with time zone"
        varchar request_ip_address
        varchar request_user_agent
    }

    COUNTRY {
        long country_id
        int geoname_id
        varchar iso2 
        varchar iso3
        positiveint iso_numeric
        varchar name
        varchar capital
        varchar continent
        float area_sq_km
        float population
        varchar tld "Top-Level Domain"
        varchar currency_code
        varchar currency_name
        varchar phone_prefix
        json languages
        json neighbours
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    SUBDIVISION {
        long subdivision_id
        int geoname_id
        long country_id
        varchar code 
        varchar name
        varchar ascii_name
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    CITY {
        long city_id
        long subdivision_id
        long country_id
        int geoname_id
        varchar name
        varchar ascii_name
        float latitude
        float longitude
        float population 
        varchar timezone
        varchar feature_code
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    AIRPORT {
        uuidv7 airport_id
        varchar(3) iata_code
        varchar(4) icao_Code
        varchar airport_name
        varchar airport_time_zone
        varchar city
        varchar country
        varchar country_code
        varchar continent
        float latitude
        float longitude
        int airport_elevation_in_feet
        varchar airport_type "SMALL / MEDIUM / LARGE"
        boolean has_scheduled_commercial_service "YES / NO"
        varchar wikipedia_page
        varchar website
        varchar flightradar24_url
        varchar radarbox_url
        varchar flightaware_url
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    AIRPORT_IMAGES {
        long airport_image_id
        int airport_id
        varchar airport_image_alt_text
        varchar airport_image_S3_key
        int airport_image_order
        timestamp created_at "with time zone"
    }

    TERMINAL {
        uuidv7 terminal_id
        int airport_id
        varchar terminal_name
        varchar terminal_code
        varchar terminal_type "DOMESTIC / INTERNATIONAL / MIXED"
        varchar terminal_description
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    TERMINAL_IMAGES {
        long terminal_image_id
        uuidv7 terminal_id
        varchar terminal_image_alt_text
        varchar terminal_image_S3_key
        int terminal_image_order
        timestamp created_at "with time zone"
    }

    LOUNGE {
        uuidv7 lounge_id
        uuidv7 terminal_id
        varchar lounge_name
        varchar lounge_description
        varchar gate_area
        time opening_time "without time zone"
        time closing_time "without time zone"
        double price
        varchar important_imformation
        varchar lounge_policy
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    LOUNGE_IMAGES {
        long lounge_image_id
        uuidv7 lounge_id
        varchar lounge_image_alt_text
        varchar lounge_image_S3_key
        int lounge_image_order
        timestamp created_at "with time zone"
    }

    AMENITY {
        int amenity_id
        varchar amenity_name
        varchar amenity_description
        varchar amenity_type "COMPLIMENTARY / FREE"
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    AMENITY_IMAGES {
        long amenity_image_id
        int amenity_id
        varchar amenity_image_alt_text
        varchar amenity_image_S3_key
        int amenity_image_order
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    BLOG_POST {
        uuidv7 blog_id
        uuidv7 profile_id
        varchar blog_title
        varchar blog_content
        timestamp created_at "with time zone"
        timestamp last_updated_at "with time zone"
    }

    BLOG_POST_IMAGE {
        uuidv7 blog_post_image_id
        uuidv7 blog_id
        varchar blog_post_image_S3_key
        varchar alt_text
        int image_order
        timestamp created_at "with time zone"
    }

    BLOG_CATEGORY {
        uuidv7 blog_category_id
        varchar category_name
        varchar category_description
        varchar category_image_S3_key
        varchar category_image_alt_text
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    COMMENT {
        uuidv7 comment_id
        uuidv7 profile_id
        uuidv7 blog_id
        uuidv7 parent_comment_id "nullable for threaded replies"
        varchar comment_content
        timestamp created_at "with time zone"
        timestamp last_updated_at "with time zone"
    }

    COMMENT_FLAG {
        uuidv7 comment_flag_id
        uuidv7 comment_id
        uuidv7 profile_id
        varchar reason
        timestamp created_at "with time zone"
    }

    COMMENT_MODERATION {
        uuidv7 comment_moderation_id
        uuidv7 comment_id
        uuidv7 profile_id "moderator"
        varchar moderation_action
        varchar moderation_reason
        timestamp created_at "with time zone"
    }

    AUDIT_LOG {
        bigint audit_log_id
        varchar entity_type "AIRPORT / LOUNGE / BLOG_POST / COMMENT, etc."
        varchar entity_id "primary key of the affected record"
        varchar actor_type "who performed the action (USER or SYSTEM)"
        varchar action_type "what happened CREATE / UPDATE / DELETE / APPROVE / FLAG, etc."
        varchar actor_email "Email ID of user, if user performed the action, otherwise Null, in case of SYSTEM"
        json changes "details, (old + new) values"
        timestamp created_at "with time zone"
    }
```


## :brain: Design Decisions
[Design Decisions.md](/Design%20Decisions.md) - What drove me to choose the way the project was made?  
[Design Decisions.md](/Learnings.md) - A collection my learnings during the course of development of this project.
