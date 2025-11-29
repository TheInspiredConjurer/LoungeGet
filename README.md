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
    USER ||--|| PROFILE : has
    PROFILE }|--|| ROLE : has
    LOUNGE ||--o{ LOUNGE_IMAGES : has
    LOUNGE }o--o{ AMENITY : provides
    AMENITY ||--o{ AMENITY_IMAGES : has
    AIRPORT ||--o{ LOUNGE : has
    PROFILE ||--o{ BLOG_POST : makes
    BLOG_POST ||--|{ COMMENT : has

    USER {
        uuidv7 user_id
        string email
    }
    PROFILE {
        uuidv7 profile_id
        uuidv7 user_id
        string first_name
        string middle_name
        string last_name
        string profile_picture
        varchar about
    }
    ROLE {
        smallint role_id
        string role "USER / ADMIN"
    }
    AIRPORT {
        int airport_id
        string iata_code
        string icao_Code
        string airport_name
        string city
        string country
        float latitude
        float longitude
    }
    LOUNGE {
        uuidv7 lounge_id
        string lounge_name
        varchar lounge_description
        time opening_time "without time zone"
        time closing_time "without time zone"
        double price
        varchar important_imformation
        varchar lounge_policy

    }
    LOUNGE_IMAGES {
        long lounge_image_id
        uuidv7 lounge_id
        int lounge_image_order

    }
    AMENITY {
        int amenity_id
        string amenity_name
        varchar amenity_description
        string amenity_type "COMPLIMENTARY / FREE"
    }
    AMENITY_IMAGES {
        long amenity_image_id
        int amenity_id
        int amenity_image_order
    }

    BLOG_POST {
        uuid blog_id
        uuidv7 profile_id
        string blog_title
        varchar blog_content
        timestamp created_at "with time zone"
        timestamp last_updated_at "with time zone"
    }

    COMMENT {
        uuidv7 comment_id
        uuidv7 profile_id
        uuidv7 blog_id
        uuidv7 parent_comment_id "for threaded replies (can be nullable)"
        varchar comment_content
        timestamp created_at "with time zone"
        timestamp last_updated_at "with time zone"
    }

    COMMENT_MODERATION {
        uuidv7 comment_moderation_id
        uuidv7 comment_id
        uuidv7 profile_id
        varchar moderation_action
        varchar moderation_reason
        timestamp created_at "with time zone"
    }



```

