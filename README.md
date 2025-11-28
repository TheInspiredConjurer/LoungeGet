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

## 📁 Database Schema

The project will follow the following schema:
```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : places
    ORDER ||--|{ ORDER_ITEM : contains
    PRODUCT ||--o{ ORDER_ITEM : includes
    CUSTOMER {
        string id
        string name
        string email
    }
    ORDER {
        string id
        date orderDate
        string status
    }
    PRODUCT {
        string id
        string name
        float price
    }
    ORDER_ITEM {
        int quantity
        float price
    }
```

