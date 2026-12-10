from django.shortcuts import render

# Create your views here.
def home(request):
    context = {
        'name': 'Mala Abhishek',
        'title': 'B.Tech (CSE - AI & ML) Student | Python & Django Developer',
        'summary': 'Tech enthusiast passionate about building clean, practical web applications using Python, Django, HTML, CSS, and Bootstrap.',
        'email': 'abhisheknt23@gmail.com',
        'phone': '+91 9392666241',
        'location': 'Hyderabad, India',
        'socials': {
            'github': 'https://github.com/abhisheknt23-blip',
            'linkedin': 'https://www.linkedin.com/in/abhishek-mala-983a82339/',
        },
        'skills': ['Python', 'Django', 'HTML5', 'CSS3', 'Bootstrap 5', 'Git & GitHub'],
        'experience': [
            {
                'role': 'Student Developer',
                'company': 'B.Tech (CSE - AIML)',
                'duration': 'Present',
                'description': 'Building full-stack web applications with Django and exploring Artificial Intelligence & Machine Learning concepts.'
            }
        ],

        
        'projects': [
            {
                'title': 'Personal Resume & Portfolio',
                'tech': 'Python, Django, HTML, Bootstrap 5',
                'description': 'A responsive profile and resume website with dark mode toggle and print-to-PDF support.',
                'link': 'https://github.com/abhisheknt23-blip'
            }
        ],

        # EDUCATION
        'education': [
            {
                'degree': 'B.Tech in Computer Science & Engineering (AI & ML)',
                'institution': 'Undergraduate Program',
                'year': '2029'
            },
            {
                'degree': 'Class 11 & 12 (Intermediate / Higher Secondary)',
                'institution': 'Sri Chaitanya Junior college',
                'year': '2025'
            },
            {
                'degree': 'Secondary School',
                'institution': 'Railway Mixed High School',
                'year': '2023'
            }
        ],
    }
    return render(request,'index.html',context)