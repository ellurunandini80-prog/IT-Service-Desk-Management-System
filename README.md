# IT Service Desk Management System

**An End-to-End IT Support Ticket Automation Platform**

A workflow-driven IT Service Desk solution built using **n8n, Python, Streamlit and PostgreSQL** to automate ticket creation, issue classification, priority assignment, department routing, ticket tracking and email notifications.

## Overview

The system streamlines employee IT support requests through automated workflows and a centralized database. Employees can raise and track tickets, while administrators can monitor requests and manage ticket status through a Streamlit dashboard.

## Key Features

- Automated ticket creation with unique incident IDs.
- Input validation and duplicate request prevention.
- Automatic issue categorization and priority assignment.
- Department-based support team routing.
- PostgreSQL ticket storage and retrieval.
- Employee ticket submission and tracking.
- Admin dashboard with search and filtering.
- Ticket status updates with email notifications.
- Operational metrics and analytics.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Admin dashboard |
| n8n | Workflow automation |
| PostgreSQL | Database |
| SQL | Database operations |
| REST APIs & Webhooks | Workflow communication |
| Gmail | Email notifications |
| Docker | Local database environment |
| Git & GitHub | Version control |

## System Architecture

```text
Employee Portal
      |
      v
n8n Ticket Creation Workflow
      |
      v
Validation and Classification
      |
      v
Priority and Team Assignment
      |
      v
PostgreSQL Database
      |
      v
Email Notification


Admin Dashboard
      |
      v
n8n Webhook APIs
      |
      +------> Retrieve Tickets
      |
      +------> Update Ticket Status
      |
      v
PostgreSQL Database
      |
      v
Status Update Email


Employee
   |
   v
Ticket Tracking API
   |
   v
PostgreSQL
   |
   v
Ticket Details
```

## Automation Workflows

The project consists of five independent n8n workflows:

| Workflow | Responsibility |
|---|---|
| IT Service Desk Automation | Validates, classifies, creates and routes tickets |
| Employee Portal | Collects employee support requests |
| Ticket Tracking | Retrieves ticket details using ticket ID |
| Admin Management | Provides ticket records to the dashboard |
| Status Update | Updates ticket status and sends email notifications |

## Dashboard Modules

- **Overview:** Ticket KPIs, status distribution and department workload.
- **Ticket Management:** Search, filter and update support tickets.
- **Analytics:** Priority, department and status analysis.
- **Settings:** Backend integration and system information.

## Project Screenshots

### Admin Dashboard
![Admin Dashboard](screenshots/01-admin-dashboard.png)

### Ticket Management
![Ticket Management](screenshots/02-ticket-management.png)

### Analytics
![Analytics](screenshots/03-analytics.png)

### Ticket Status Summary
![Ticket Status Summary](screenshots/04-ticket-status-summary.png)

### Dashboard Settings
![Dashboard Settings](screenshots/05-dashboard-settings.png)

### System Information
![System Information](screenshots/06-system-information.png)

### n8n Automation Workflows

![Ticket Creation Workflow](screenshots/07-ticket-creation-workflow.png)

![Employee Portal Workflow](screenshots/08-employee-portal-workflow.png)

![Ticket Tracking Workflow](screenshots/09-ticket-tracking-workflow.png)

![Admin Management Workflow](screenshots/10-admin-management-workflow.png)

![Status Update Workflow](screenshots/11-status-update-workflow.png)

### Execution and Integration

![Successful Workflow Execution](screenshots/12-main-workflow-successful-execution.png)

![PostgreSQL Database Verification](screenshots/13-postgresql-ticket-database-verification.png)

![Status Update Email](screenshots/14-ticket-status-update-email.png)

![New Ticket Creation Email](screenshots/15-new-ticket-creation-email.png)

![Ticket Tracking API Response](screenshots/16-ticket-tracking-api-response.png)

![Admin Ticket Status Update](screenshots/17-admin-ticket-status-update.png)

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/webhook/it-service-ticket` | Create a ticket |
| GET | `/webhook/ticket-status` | Track a ticket |
| GET | `/webhook/admin-tickets` | Retrieve tickets |
| POST | `/webhook/update-ticket-status` | Update ticket status |

## Database

**Database:** PostgreSQL  
**Table:** `public.tickets`

Main fields include:

`ticket_id`, `employee_name`, `employee_email`, `department`, `issue`, `status`, `priority`, `category`, `assigned_team`, `created_at`, `updated_at`, `idempotency_key`.

## Project Structure

```text
IT-Service-Desk-Management-System/
│
├── n8n-workflows/
│   ├── IT Service Desk Automation.json
│   ├── IT-Service Desk-Employee Portal.json
│   ├── IT Service Desk-Ticket Tracking.json
│   ├── IT Service Desk - Admin Management.json
│   └── IT Service Desk-Status Update.json
│
├── screenshots/
├── app.py
├── README.md
└── .gitignore
```

## Installation and Execution

**1. Clone the repository**

```bash
git clone https://github.com/ellurunandini80-prog/IT-Service-Desk-Management-System.git
cd IT-Service-Desk-Management-System
```

**2. Install dependencies**

```bash
pip install streamlit requests pandas
```

**3. Start the backend**

- Start Docker Desktop and PostgreSQL.
- Start n8n.
- Import the five workflow JSON files.
- Configure PostgreSQL and Gmail credentials.
- Activate the required workflows.

**4. Run the dashboard**

```bash
streamlit run app.py
```

Dashboard URL: `http://localhost:8501`

*Note: The dashboard currently uses local n8n webhook URLs. Configure the URLs according to your environment.*

## Validation

The implementation has been tested for:

- Ticket creation and input validation.
- Duplicate request prevention.
- Ticket classification and priority assignment.
- Database insertion and retrieval.
- Employee ticket tracking.
- Admin ticket management.
- Ticket status updates.
- Automated email notifications.

## Author

**Elluru Nandini**  
B.Tech – Computer Science and Engineering

GitHub: [ellurunandini80-prog](https://github.com/ellurunandini80-prog)

---

*IT Service Desk Management System — Workflow Automation | API Integration | Database Management*