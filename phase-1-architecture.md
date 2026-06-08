# ATS Flow - Phase 1 Documentation

## Project Overview

ATS Flow is a production-oriented AI-Powered Applicant Tracking System (ATS) built using Django and PostgreSQL.

The objective is to create a scalable recruitment platform that supports:

* Recruiters
* Candidates
* Companies
* Jobs
* Applications
* AI Resume Analysis
* Candidate Ranking

This document summarizes all architectural decisions, concepts learned, implementation details, and challenges encountered during Phase 1.

---

# Phase 1 Goals

The primary objective of Phase 1 was to establish the foundation of the application:

* Project Setup
* PostgreSQL Integration
* Custom User Model
* Authentication System
* Profile Management
* UI Foundation

---

# Technology Stack

## Backend

* Python 3.13
* Django 6
* PostgreSQL 18

## Frontend

* Django Templates
* Bootstrap 5
* Custom CSS

## Database

* PostgreSQL

---

# PostgreSQL Design Decisions

## Separate Database User

Instead of using the Ubuntu user directly, a dedicated PostgreSQL user was created.

### Created User

```sql
CREATE USER ats_user WITH PASSWORD 'root';
```

### Created Database

```sql
CREATE DATABASE ats_db OWNER ats_user;
```

## Reason

Advantages:

* Better security
* Project isolation
* Easier deployment
* Multiple projects can coexist
* Follows production standards

Avoided:

```text
Ubuntu User
     ↓
All Databases
```

Used:

```text
ats_user
     ↓
ats_db
```

---

# Django Project Structure

Initial structure:

```text
AtsFlow/
├── accounts/
├── config/
├── manage.py
```

Reason:

The Accounts module is the core dependency for all future modules.

Every future entity depends on authentication.

---

# Custom User Model

## Decision

A custom user model was implemented before any migrations.

Used:

```python
class User(AbstractUser)
```

instead of:

```python
django.contrib.auth.models.User
```

## Reason

Future ATS requirements:

* Recruiter
* Candidate
* Additional user attributes

Using Django's default User model would make future modifications difficult.

---

# User Roles

Implemented:

```python
class Role(models.TextChoices):
    RECRUITER = "RECRUITER"
    CANDIDATE = "CANDIDATE"
```

User field:

```python
role = models.CharField(
    max_length=20,
    choices=Role.choices
)
```

## Reason

ATS users belong to different categories.

Examples:

```text
Recruiter
Candidate
```

Future permissions and dashboards will depend on role.

---

# Why TextChoices?

Advantages:

* Cleaner code
* Centralized choices
* IDE autocompletion
* Reduced typo risk

Example:

```python
user.role == User.Role.RECRUITER
```

instead of:

```python
user.role == "RECRUITER"
```

---

# Profile Model

## Problem

The User model should not contain every possible field.

Avoid:

```text
User
├── username
├── email
├── github
├── linkedin
├── bio
├── portfolio
├── resume
├── experience
```

This becomes bloated.

## Solution

Created:

```python
class Profile(models.Model)
```

Relationship:

```python
user = models.OneToOneField(
    User,
    on_delete=models.CASCADE,
    related_name="profile"
)
```

---

# Why OneToOneField?

Relationship:

```text
User
  ↔
Profile
```

One user owns exactly one profile.

Examples:

```text
developer
     ↓
developer profile
```

---

# Why CASCADE?

If a user is deleted:

```text
Delete User
     ↓
Delete Profile
```

Prevents orphan data.

---

# Signals

Implemented:

```python
post_save
```

Signal purpose:

Automatically create Profile whenever a User is created.

Example:

```text
User Created
      ↓
Signal Triggered
      ↓
Profile Created
```

---

# Challenge Faced

Pylance Warning:

```text
accounts.signals is not accessed
```

## Explanation

Signals are imported for side effects.

Used:

```python
ready()
```

inside:

```python
accounts/apps.py
```

This is expected behavior.

---

# Authentication Architecture

Implemented:

## Register

```python
RegisterView(CreateView)
```

## Login

```python
CustomLoginView(LoginView)
```

## Logout

```python
CustomLogoutView(LogoutView)
```

## Profile

```python
ProfileView(DetailView)
```

## Dashboard

```python
HomeView(TemplateView)
```

---

# Why Class-Based Views?

Advantages:

* Less code
* Reusable
* Built-in functionality
* Easier scaling

Examples:

```python
CreateView
DetailView
ListView
UpdateView
DeleteView
```

---

# LoginRequiredMixin

Used:

```python
class HomeView(
    LoginRequiredMixin,
    TemplateView
)
```

Purpose:

Protect private pages.

Before:

```text
Anyone
   ↓
Dashboard
```

After:

```text
Anonymous User
      ↓
Redirect Login
```

---

# Register Form Validation

Custom validation:

```python
clean_role()
```

Purpose:

Prevent empty role selection.

---

# Challenge Faced

Form submission appeared to fail.

Cause:

Validation errors were not displayed.

Errors found:

```text
Role missing
Email already exists
Password too short
```

Solution:

Display form errors in template.

---

# Template Architecture

Decision:

App-level templates.

Used:

```text
accounts/templates/accounts/
```

instead of:

```text
templates/
```

## Reason

Improves app reusability.

Templates remain self-contained.

---

# Static Files Architecture

Decision:

App-level static files.

Used:

```text
accounts/static/accounts/
```

instead of:

```text
static/
```

## Reason

Avoid naming collisions.

Example:

```text
accounts/css/style.css
companies/css/style.css
jobs/css/style.css
```

---

# UI Architecture

Created:

```text
base.html
```

Purpose:

Shared layout.

Contains:

* Navbar
* Footer
* Global CSS
* Bootstrap

---

# Authentication Layout Architecture

Created:

```text
base_auth.html
```

Purpose:

Dedicated authentication layout.

Used by:

* Login
* Register
* Password Reset

Reason:

Authentication pages differ from dashboard pages.

---

# Branding Partial

Created:

```text
auth_branding.html
```

Purpose:

Reuse branding section across:

* Login
* Register

Benefits:

* DRY Principle
* Easier maintenance

---

# UI Design Decisions

Initial color:

```text
Purple Gradient
```

Final decision:

```text
Enterprise Blue
```

Reason:

ATS products should feel:

* Professional
* Trustworthy
* Enterprise-ready

Inspired by:

* LinkedIn
* Workday
* Greenhouse
* Lever

---

# Form Styling

Created:

```python
CustomAuthenticationForm
```

Purpose:

Apply Bootstrap classes automatically.

Result:

Professional form controls.

---

# Challenges Faced During Development

## PostgreSQL Command Error

Attempted:

```bash
CREATE DATABASE ats_db;
```

outside PostgreSQL shell.

Issue:

```text
CREATE: command not found
```

Solution:

Use:

```bash
sudo -u postgres psql
```

---

## Migration Confusion

Observed:

```text
accounts
(no migrations)
```

Cause:

User model migration not created.

Solution:

```bash
python manage.py makemigrations
```

---

## Profile Creation Verification

Validated:

```python
user.profile
```

Successfully returned:

```text
<Profile: test_candidate Profile>
```

Confirming signal functionality.

---

## Login Page Styling

Initial version:

```text
Bootstrap Card
```

Final version:

```text
Enterprise ATS Authentication Screen
```

with:

* Branding panel
* Responsive layout
* ATS messaging
* Professional forms

---

# Current ER Diagram

```text
┌──────────────┐
│     User     │
├──────────────┤
│ id           │
│ username     │
│ email        │
│ role         │
│ phone_number │
└──────┬───────┘
       │
       │ OneToOne
       ▼
┌──────────────┐
│   Profile    │
├──────────────┤
│ bio          │
│ linkedin     │
│ github       │
│ portfolio    │
└──────────────┘
```

---

# Phase 1 Outcome

Authentication module completed successfully.

The project now has:

* Production-ready user architecture
* PostgreSQL integration
* Profile management
* Authentication workflow
* ATS-themed UI foundation
* Scalable project structure

Ready for:

## Phase 2

Companies Module

```text
User
  ↓
Company
```
