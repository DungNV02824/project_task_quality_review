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
   
2. Restart your Odoo service.
3. Activate **Developer Mode** in Odoo.
4. Go to **Apps** > Click **Update Apps List**.
5. Search for `Project Task Quality Review` and click **Install**.

### Configuration & Usage Instructions

**Important Setup:** Since this module dynamically identifies the Review stage, you must configure the Task Stages first:
1. Go to **Project** -> **Configuration** -> **Task Stages**.
2. Open your target review stage (e.g., "Ready for Review").
3. Check the box **"Là giai đoạn Đánh giá chất lượng"** (Is Quality Review Stage) and Save.

**How to Test the Workflow:**
1. Open a Project and assign a **Quality Inspector (QA)** in the project settings.
2. Create a Task and move it to the configured "Review" stage. Notice the Inspector is automatically added to the assignees.
3. Open the task, you will see the **"Mark review passed"** button in the header.
4. Try moving the task to "Done" *without* clicking the button -> You should see a Validation Error.
5. Click the button, the `is_done` flag will be checked, and the timestamp will be recorded. Now you can move the task to Done.
