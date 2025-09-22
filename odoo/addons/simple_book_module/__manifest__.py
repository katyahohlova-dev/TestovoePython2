{
    'name':'Simple Book Module',
    'version':'1.0',
    'summary': 'Simple book management',
    'description': """
        Этот модуль добавляет модели книг и авторов 
        с соответствующими представлениями
    """,
    'category': 'Tools', 
    'author': 'Your Name',
    'website': '',
    'depends': ['base'], 
    'data': [
        'security/ir.model.access.csv',
        'views/book_views.xml',
        'views/menu.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
}