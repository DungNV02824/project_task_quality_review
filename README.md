# Project Task Quality Review (Odoo 19)

A custom Odoo 19 module that extends the core Project application by implementing a mandatory Quality Assurance (QA) workflow before tasks can be marked as Done.

## Key Features
1. **Quality Inspector:** Assign a specific QA Inspector at the Project level.
2. **Auto-Assignment:** Tasks are automatically assigned to the Inspector when moved to a designated "Quality Review" stage.
3. **One-Click Approval:** Inspectors get a "Mark review passed" button, which flags the task as `is_done = True` and records the audit timestamp (`quality_inspected_date`).
4. **Strict Validation:** A server-side validation error prevents users from moving tasks to the "Done" stage (or marking them completed) if the QA review hasn't been passed.

## Installation & Running Instructions
1. Clone this repository into your Odoo `addons` path:
   ```bash
   cd /path/to/your/odoo/addons
   git clone https://github.com/YOUR_USERNAME/project_task_quality_review.git