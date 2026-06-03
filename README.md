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
erDiagram

    USER ||--|| USER_PROFILE : has
    USER_PROFILE }|--|| ROLE : has
    AIRPORT ||--o{ LOUNGE : has
    LOUNGE }o--o{ AMENITY : provides
    AIRPORT ||--o{ AIRPORT_IMAGES : has
    AIRPORT ||--o{ TERMINAL : has
    TERMINAL ||--o{ LOUNGE : has
    LOUNGE }o--o{ AMENITY : provides
    AIRPORT ||--o{ AIRPORT_IMAGES : has
    LOUNGE ||--o{ LOUNGE_IMAGES : has
    AMENITY ||--o{ AMENITY_IMAGES : has
    USER_PROFILE ||--o{ BLOG_POST : makes
    BLOG_POST ||--|{ COMMENT : has
    BLOG_POST }o--o{ BLOG_CATEGORY : belongs_to
    BLOG_POST ||--o{ BLOG_POST_IMAGE : has
    COMMENT ||--|{ COMMENT : replies_to
    COMMENT ||--|{ COMMENT_FLAG : flagged_by
    COMMENT ||--|| COMMENT_MODERATION : moderated_by

    USER_PROFILE ||--|{ COMMENT : writes
    USER_PROFILE ||--|{ COMMENT_FLAG : flags
    USER_PROFILE ||--|{ COMMENT_MODERATION : moderates
    USER_PROFILE ||--|{ AUDIT_LOG : performs

    USER ||--o{ PASSWORD_RESET_TOKEN : requests

    USER {
        uuidv7 user_id
        varchar email
        varchar password "(provided by django)"
        boolean is_email_verified
        timestamp last_login "with time zone (provided by django)"
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
        boolean is_active
        boolean is_staff
    }

    USER_PROFILE {
        uuidv7 user_profile_id
        uuidv7 user_id
        varchar first_name
        varchar middle_name
        varchar last_name
        varchar user_profile_picture
        varchar about
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    ROLE {
        smallint role_id
        varchar role "USER / ADMIN"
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

    AIRPORT {
        long airport_id
        varchar(3) iata_code
        varchar(4) icao_Code
        varchar airport_name
        varchar airport_time_zone
        varchar city
        varchar country
        varchar country_code
        varchar subdivision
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
        int airport_image_id
        int airport_id
        varchar airport_image_alt_text
        varchar airport_image_S3_key
        int airport_image_order
        timestamp created_at "with time zone"
    }

    TERMINAL {
        uuidv7 terminal_id
        long airport_id
        varchar terminal_name
        varchar terminal_code
        varchar terminal_type "DOMESTIC / INTERNATIONAL / MIXED"
        varchar terminal_description
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    TERMINAL_IMAGES {
        int terminal_image_id
        int terminal_id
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
        int lounge_image_id
        uuidv7 lounge_id
        varchar lounge_image_alt_text
        varchar lounge_image_S3_key
        int lounge_image_order
        timestamp created_at "with time zone"

    }
    TERMINAL {
        uuidv7 terminal_id
        long airport_id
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
    AMENITY {
        long amenity_id
        varchar amenity_name
        varchar amenity_description
        varchar amenity_type "COMPLIMENTARY / FREE"
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }
    
    AMENITY_IMAGES {
        int amenity_image_id
        int amenity_id
        varchar amenity_image_alt_text
        varchar amenity_image_S3_key
        int amenity_image_order
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    BLOG_POST {
        uuidv7 blog_id
        uuidv7 user_profile_id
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
        int blog_category_id
        varchar category_name
        varchar category_description
        varchar category_image_S3_key
        varchar category_image_alt_text
        timestamp created_at "with time zone"
        timestamp updated_at "with time zone"
    }

    COMMENT {
        uuidv7 comment_id
        uuidv7 user_profile_id
        uuidv7 blog_id
        uuidv7 parent_comment_id "nullable for threaded replies"
        varchar comment_content
        timestamp created_at "with time zone"
        timestamp last_updated_at "with time zone"
    }

    COMMENT_FLAG {
        uuidv7 comment_flag_id
        uuidv7 comment_id
        uuidv7 user_profile_id
        varchar reason
        timestamp created_at "with time zone"
    }

    COMMENT_MODERATION {
        uuidv7 comment_moderation_id
        uuidv7 comment_id
        uuidv7 user_profile_id "moderator"
        varchar moderation_action
        varchar moderation_reason
        timestamp created_at "with time zone"
    }

    AUDIT_LOG {
        uuidv7 audit_log_id
        uuidv7 actor_profile_id "who performed the action"
        varchar entity_type "AIRPORT / LOUNGE / BLOG_POST / COMMENT, etc."
        varchar action_type "CREATE / UPDATE / DELETE / APPROVE / FLAG, etc."
        uuid entity_id "primary key of the affected record"
        json metadata "details, before/after values, optional"
        timestamp created_at "with time zone"
    }

```