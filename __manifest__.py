{
    'name': 'Project Task Quality Review',
    'version': '19.0.1.0.0',
    'category': 'Services/Project',
    'summary': 'Implement a Task Quality Review workflow before task completion',
    'description': 'Adds a QA process to projects, auto-assigns inspectors, and blocks task completion until QA is passed.',
    'depends': ['project'],
    'data': [
        'views/project_project_views.xml',
        'views/project_task_type_views.xml',
        'views/project_task_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}