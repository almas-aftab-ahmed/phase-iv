# Data Model: Todo App Full-Stack

**Feature**: Todo App Full-Stack
**Date**: 2026-02-08
**Author**: Assistant

## Overview

This document defines the data models for the full-stack todo application, including entities, their attributes, relationships, and validation rules based on the feature requirements.

## Entities

### User

Represents a registered user of the application with authentication credentials and profile information.

**Attributes:**
- `id` (UUID, Primary Key)
  - Unique identifier for the user
  - Auto-generated on creation
- `email` (String, Required, Unique)
  - User's email address for login
  - Must be a valid email format
  - Indexed for efficient lookup
- `hashed_password` (String, Required)
  - BCrypt-hashed password
  - Never stored in plain text
- `first_name` (String, Optional)
  - User's first name
  - Max length: 50 characters
- `last_name` (String, Optional)
  - User's last name
  - Max length: 50 characters
- `is_active` (Boolean, Default: True)
  - Indicates if the user account is active
- `created_at` (DateTime, Required)
  - Timestamp when the user was created
  - Auto-populated on creation
- `updated_at` (DateTime, Required)
  - Timestamp when the user was last updated
  - Auto-updated on modification

**Validation Rules:**
- Email must be a valid email format
- Email must be unique across all users
- Password must meet minimum complexity requirements (8+ characters)
- First and last names must not exceed 50 characters if provided

**Relationships:**
- One-to-Many: User has many Tasks

### Task

Represents a todo item with content text, completion status, and metadata (timestamps, owner).

**Attributes:**
- `id` (UUID, Primary Key)
  - Unique identifier for the task
  - Auto-generated on creation
- `user_id` (UUID, Foreign Key)
  - References the user who owns this task
  - Required field
- `title` (String, Required)
  - Brief title or summary of the task
  - Max length: 200 characters
- `description` (Text, Optional)
  - Detailed description of the task
  - Max length: 1000 characters
- `status` (Enum, Required, Default: 'pending')
  - Current status of the task
  - Values: 'pending', 'in_progress', 'completed'
- `priority` (Enum, Optional, Default: 'medium')
  - Priority level of the task
  - Values: 'low', 'medium', 'high', 'urgent'
- `due_date` (DateTime, Optional)
  - Deadline for completing the task
- `completed_at` (DateTime, Optional)
  - Timestamp when the task was marked as completed
- `created_at` (DateTime, Required)
  - Timestamp when the task was created
  - Auto-populated on creation
- `updated_at` (DateTime, Required)
  - Timestamp when the task was last updated
  - Auto-updated on modification

**Validation Rules:**
- Title must be provided and not exceed 200 characters
- Description, if provided, must not exceed 1000 characters
- Status must be one of the allowed enum values
- Priority, if provided, must be one of the allowed enum values
- Due date, if provided, must be in the future
- Completed at timestamp can only be set when status is 'completed'

**Relationships:**
- Many-to-One: Task belongs to one User

## Relationships

### User → Task (One-to-Many)
- A User can have multiple Tasks
- Each Task belongs to exactly one User
- Foreign key constraint on Task.user_id referencing User.id
- Cascade delete: When a User is deleted, all their Tasks are also deleted

## State Transitions

### Task Status Transitions
- `pending` → `in_progress`: When user starts working on the task
- `in_progress` → `pending`: When user pauses work on the task
- `pending` → `completed`: When user marks task as completed
- `in_progress` → `completed`: When user finishes working on the task
- `completed` → `pending`: When user reopens a completed task

### Validation on State Changes
- When status changes to 'completed', completed_at field must be set to current timestamp
- When status changes from 'completed' to any other status, completed_at field must be cleared
- Only the task owner (user) can modify the task status

## Indexes

### Database Indexes for Performance
- User.email: Unique index for efficient login lookups
- Task.user_id: Index for efficient retrieval of user's tasks
- Task.status: Index for filtering tasks by status
- Task.due_date: Index for sorting and filtering by due date
- Task.created_at: Index for chronological ordering of tasks

## Constraints

### Business Logic Constraints
- A user cannot access or modify tasks owned by other users
- Completed tasks cannot be modified except to reopen them (change status back to pending)
- Tasks must have a valid owner (user_id must reference an existing user)
- Task titles must not be empty or consist only of whitespace

## Audit Trail

### Change Tracking
- created_at and updated_at fields on both User and Task entities
- Potential for future enhancement: activity log table to track all changes to tasks
- Soft deletes could be implemented if needed to maintain historical data