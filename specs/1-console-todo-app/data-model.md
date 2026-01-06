# Data Model: Console Todo Application

## Task Entity

### Fields
- `id`: Integer (auto-increment, unique identifier)
- `title`: String (required, non-empty)
- `description`: String (optional, can be empty)
- `completed`: Boolean (default: False)

### Validation Rules
- Title must not be empty when creating or updating
- ID must be unique
- ID must be a positive integer

### State Transitions
- `incomplete` → `completed` (when user marks task as complete)
- `completed` → `incomplete` (when user marks task as incomplete)