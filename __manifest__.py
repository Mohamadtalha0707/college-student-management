{
    'name': 'College Student Management',
    'version': '1.0',
    'category': 'Education',
    'summary': 'Manage college student records',
    'description': 'A simple module to manage student information.',

    'depends': ['base'],

    'data': [
    'security/ir.model.access.csv',
    'views/student_views.xml',
     'views/student_menus.xml',
     ],
    'installable': True,
    'application': True,
}
