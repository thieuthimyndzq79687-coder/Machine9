# Overview

This is a Flask-based Equipment Maintenance Inspection System designed for industrial environments. The application enables users to perform structured maintenance inspections on various equipment and machinery, with support for Vietnamese language interface. The system provides a systematic approach to equipment evaluation using predefined categories and criteria, allowing maintenance personnel to record inspection results and track equipment condition over time.

## Replit Environment Setup

**Status**: Successfully configured and running in Replit environment

- **Database**: PostgreSQL database provisioned via Replit's built-in database service
- **Frontend Workflow**: Configured on port 5000 with webview output
- **Deployment**: Configured for autoscale deployment with gunicorn
- **Sample Data**: Database initialized with 3 sample equipment items and 12 inspection criteria
- **User Accounts**: Authentication system initialized with admin and department user accounts

### Login Credentials

**Admin Account**:
- Username: `admin`
- Password: `admin123`

**Department User Accounts**:
- Username: `user_sx_a` / Password: `123456` (Production Workshop A)
- Username: `user_sx_b` / Password: `123456` (Production Workshop B)
- Username: `user_kt` / Password: `123456` (Technical Department)

### Recent Changes
- **2025-10-01**: Initial Replit environment setup completed
  - PostgreSQL database created and connected
  - Workflow configured for Flask application on port 5000
  - Sample data and authentication system initialized
  - Deployment configuration completed

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Template Engine**: Jinja2 templates with Bootstrap 5 for responsive UI
- **Styling Framework**: Bootstrap 5 with Font Awesome icons for professional appearance
- **User Interface**: Multi-page application with equipment selection, inspection forms, and history views
- **Form Handling**: Server-side form processing with Flask's request handling

## Backend Architecture
- **Web Framework**: Flask with modular structure separating concerns
- **Database ORM**: SQLAlchemy with Flask-SQLAlchemy extension for database operations
- **Model Design**: Relational data model with proper foreign key relationships
- **Route Structure**: RESTful-style routes for equipment selection, inspection forms, and data submission

## Data Model Design
- **Equipment Management**: Central equipment table with unique codes and location tracking
- **Inspection Categories**: Hierarchical organization of inspection criteria with ordering support
- **Evaluation Criteria**: Detailed inspection standards with evaluation methods
- **Results Tracking**: Comprehensive inspection records linking equipment, inspectors, and evaluation results

## Application Flow
- **Equipment Selection**: Users choose from available equipment on the main page
- **Dynamic Form Generation**: Inspection forms are dynamically generated based on equipment-specific categories and criteria
- **Result Recording**: Inspection results are stored with timestamp, inspector information, and detailed evaluation outcomes
- **History Tracking**: Complete audit trail of all inspections performed

## Configuration Management
- **Environment Variables**: Database URL and session secrets managed through environment variables
- **Database Configuration**: SQLAlchemy engine options configured for connection pooling and reliability
- **Session Management**: Secure session handling with configurable secret keys

# External Dependencies

## Core Framework Dependencies
- **Flask**: Primary web framework for application structure and routing
- **Flask-SQLAlchemy**: Database ORM integration for data persistence
- **SQLAlchemy**: Core database toolkit with DeclarativeBase for model definitions

## Frontend Dependencies
- **Bootstrap 5**: CSS framework delivered via CDN for responsive design
- **Font Awesome 6**: Icon library via CDN for enhanced user interface

## Database Requirements
- **SQLAlchemy-compatible database**: Configured through DATABASE_URL environment variable
- **Connection pooling**: Implemented with pool_recycle and pool_pre_ping options for reliability

## Development Tools
- **Sample Data Initialization**: Automated data seeding script for development and testing environments
- **Database Migration**: Built-in table creation and schema management through SQLAlchemy