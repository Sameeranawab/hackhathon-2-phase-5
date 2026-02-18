# Data Model: Advanced Cloud Deployment

## Entities

### Task
- **Fields**:
  - id (UUID, primary key)
  - title (string, required, max 255 chars)
  - description (text, optional)
  - status (enum: pending, in-progress, completed, cancelled)
  - due_date (datetime, optional)
  - recurrence_pattern (string, optional, e.g., "daily", "weekly", "monthly")
  - user_id (UUID, foreign key to User, nullable for guest tasks)
  - created_at (datetime, auto-generated)
  - updated_at (datetime, auto-generated)
  - completed_at (datetime, optional)

- **Validation Rules**:
  - Title must be 1-255 characters
  - Due date cannot be in the past
  - Status transitions must follow logical sequence (pending → in-progress → completed/cancelled)

- **Relationships**:
  - Belongs to one User (optional for guest tasks)
  - Has many Notifications (one-to-many)

### User
- **Fields**:
  - id (UUID, primary key)
  - email (string, unique, required)
  - password_hash (string, required)
  - first_name (string, optional, max 100 chars)
  - last_name (string, optional, max 100 chars)
  - phone_number (string, optional, for SMS notifications)
  - is_verified (boolean, default: false)
  - two_factor_enabled (boolean, default: false)
  - two_factor_secret (string, optional, encrypted)
  - role (enum: user, admin, guest)
  - created_at (datetime, auto-generated)
  - updated_at (datetime, auto-generated)
  - last_login_at (datetime, optional)

- **Validation Rules**:
  - Email must be valid format and unique
  - Password must meet complexity requirements (8+ chars, mixed case, numbers, special chars)
  - Phone number must be in E.164 format if provided

- **Relationships**:
  - Has many Tasks (one-to-many)
  - Has many Notifications (one-to-many)

### Guest
- **Fields**:
  - id (UUID, primary key)
  - session_id (string, required, links to browser session)
  - created_at (datetime, auto-generated)
  - expires_at (datetime, auto-generated, typically 24 hours from creation)

- **Validation Rules**:
  - Session ID must be unique
  - Guest records expire after 24 hours

- **Relationships**:
  - Has many Tasks (one-to-many, session-bound tasks)

### Event
- **Fields**:
  - id (UUID, primary key)
  - event_type (enum: task.created, task.updated, task.completed, task.reminder)
  - payload (JSON, contains relevant data for the event)
  - topic (string, Kafka topic name)
  - processed (boolean, default: false)
  - created_at (datetime, auto-generated)

- **Validation Rules**:
  - Event type must be one of the predefined values
  - Payload must be valid JSON

- **Relationships**:
  - Associated with a Task (via payload)

### Notification
- **Fields**:
  - id (UUID, primary key)
  - user_id (UUID, foreign key to User)
  - task_id (UUID, foreign key to Task)
  - channel (enum: email, sms, push)
  - message (text, required)
  - scheduled_at (datetime, when to send)
  - sent_at (datetime, when sent, nullable)
  - status (enum: pending, sent, failed)
  - created_at (datetime, auto-generated)
  - updated_at (datetime, auto-generated)

- **Validation Rules**:
  - Channel must be one of the supported notification types
  - Scheduled time cannot be in the past

- **Relationships**:
  - Belongs to one User
  - Belongs to one Task