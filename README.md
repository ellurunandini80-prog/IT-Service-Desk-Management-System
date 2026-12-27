# IT Service Desk Management System
### Enterprise Workflow Automation | n8n · Python · Streamlit · PostgreSQL

An end-to-end IT Service Desk Management System that automates employee support ticket creation, validation, assignment, tracking, status updates, and email notifications.

The solution combines **workflow automation, REST API integration, relational database management, and an administrative dashboard** to streamline IT support operations and reduce manual ticket-handling effort.

---

## Project Overview

In traditional IT support environments, employees often report technical issues through emails or manual communication. This can lead to delayed responses, duplicate requests, limited visibility, and inefficient ticket management.

This project addresses these challenges through an automated ticket management platform.

Employees can raise support tickets, administrators can monitor and manage requests, and employees can track ticket progress. n8n orchestrates the backend automation, PostgreSQL stores ticket records, and Streamlit provides the administrative interface.

## Key Features

- **Automated Ticket Creation:** Accepts employee support requests through an online form.
- **Input Validation:** Checks submitted ticket information before processing.
- **Duplicate Prevention:** Uses idempotency keys to prevent duplicate ticket creation.
- **Automatic Ticket Identification:** Generates unique incident ticket IDs.
- **Ticket Categorization and Routing:** Organizes tickets by issue category and assigns the appropriate support team.
- **Email Notifications:** Sends automated emails when tickets are created or their status changes.
- **Ticket Tracking:** Allows employees to retrieve ticket information using a ticket ID.
- **Admin Dashboard:** Provides ticket overview, search, filtering, and management.
- **Status Management:** Allows administrators to update ticket statuses.
- **Database Integration:** Stores and retrieves ticket information using PostgreSQL.

## System Architecture

```text
             EMPLOYEE
                |
                v
       Employee Portal Form
                |
                v
        n8n Automation Engine
                |
        Input Validation
                |
        Duplicate Prevention
                |
        Ticket ID Generation
                |
        Ticket Categorization
                |
        Department Routing
                |
                v
           PostgreSQL
                |
       +--------+---------+
       |                  |
       v                  v
  Gmail Notification   Admin Dashboard
                          |
                   Ticket Management
                          |
                   Status Update API
                          |
                          v
                      PostgreSQL
                          |
                          v
                 Status Email Alert
```

## Technology Stack

| Layer | Technology |
|---|---|
| Workflow Automation | n8n |
| Programming Language | Python |
| Admin Dashboard | Streamlit |
| Database | PostgreSQL |
| API Integration | REST API, HTTP Request |
| Notifications | Gmail |
| Data Processing | Pandas |
| HTTP Communication | Python Requests |
| Containerization | Docker |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |

## n8n Workflow Design

The backend is divided into independent workflows to maintain modularity and simplify maintenance.

| Workflow | Responsibility |
|---|---|
| IT Service Desk Automation | Ticket creation, validation, duplicate prevention, routing and notification |
| Employee Portal | Collects employee information and submits requests |
| Ticket Tracking | Retrieves ticket details using the ticket ID |
| Admin Management | Retrieves ticket records for administration |
| Status Update | Updates ticket status and sends email notifications |

Workflow JSON exports are available in the `n8n-workflows/` directory.

## Admin Dashboard

The Streamlit dashboard provides an administrative interface for monitoring and managing IT support requests.

**Dashboard capabilities:**
- Operations overview and ticket metrics
- Ticket status distribution
- Department workload analysis
- Ticket search and filtering
- Ticket record inspection
- Administrative status updates

## Project Structure

```text
IT-Service-Desk-Management-System/
│
├── app.py
│
├── n8n-workflows/
│   ├── IT Service Desk Automation.json
│   ├── IT Service Desk Employee Portal.json
│   ├── IT Service Desk Ticket Tracking.json
│   ├── IT Service Desk Admin Management.json
│   └── IT Service Desk Status Update.json
│
├── screenshots/
│   ├── 01-admin-dashboard.png
│   ├── 02-ticket-management.png
│   ├── 03-analytics.png
│   ├── 04-ticket-status-summary.png
│   ├── 05-dashboard-settings.png
│   ├── 06-system-information.png
│   └── ...
│
└── README.md
```

## Installation and Setup

### Prerequisites

Install or configure the following:

- Python
- Docker Desktop
- n8n
- PostgreSQL
- Visual Studio Code

### 1. Clone the Repository

```bash
git clone <https://github.com/ellurunandini80-prog/IT-Service-Desk-Management-System.git>
cd IT-Service-Desk-Management-System
```

### 2. Install Python Dependencies

```bash
pip install streamlit requests pandas
```

### 3. Start the Services

Start the PostgreSQL and n8n services using your Docker configuration.

Make sure the database and n8n services are running before launching the dashboard.

### 4. Configure n8n Workflows

1. Open your local n8n instance.
2. Import the workflow JSON files from `n8n-workflows/`.
3. Configure the PostgreSQL and Gmail credentials.
4. Verify webhook endpoints and activate the workflows.

### 5. Configure the Dashboard

Check the API endpoint configuration in `app.py` and ensure it matches your active n8n webhook URLs.

### 6. Run the Dashboard

```bash
python -m streamlit run app.py
```

Open the local Streamlit URL displayed in the terminal.

## Database Design

The system uses PostgreSQL to maintain structured ticket information.

**Ticket records include:**

- Ticket ID
- Employee name and email
- Department
- Issue description
- Ticket status
- Priority
- Category
- Assigned support team
- Creation timestamp
- Last updated timestamp
- Idempotency key

## API Integration

The system communicates through n8n webhook endpoints.

| Endpoint | Method | Purpose |
|---|---|---|
| `/webhook/it-service-ticket` | POST | Create a support ticket |
| `/webhook/ticket-status` | GET | Retrieve ticket details |
| `/webhook/admin-tickets` | GET | Retrieve administrative ticket records |
| `/webhook/update-ticket-status` | POST | Update ticket status |

These endpoints are configured for the local development environment. Update the base URL when deploying to another environment.

## Business Value

This project demonstrates how workflow automation can improve IT service operations by:

- Reducing repetitive manual ticket-processing tasks.
- Improving ticket visibility and traceability.
- Preventing duplicate submissions.
- Providing timely email communication.
- Centralizing support ticket information.
- Supporting modular and maintainable automation workflows.

## Security Considerations

- Credentials should be configured through secure n8n credentials.
- API keys, passwords, and tokens should never be committed to GitHub.
- Production deployments should use HTTPS and appropriate authentication.
- Database access should follow least-privilege principles.
- Local development webhook URLs should be replaced with secured deployment URLs.

## Future Enhancements

- Role-based authentication for employees and administrators.
- SLA monitoring and escalation workflows.
- Advanced reporting and performance analytics.
- Priority-based automated ticket assignment.
- Deployment to a cloud environment.
- Audit logs and detailed activity history.

## Author

**Elluru Nandini**

B.Tech – Computer Science and Engineering

**Project Domain:** IT Service Management · Workflow Automation · Backend Integration

**Technologies:** n8n | Python | Streamlit | PostgreSQL | Docker | REST APIs

---

*Built to demonstrate practical workflow automation, API integration, database operations, and enterprise-oriented application development.*