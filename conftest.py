import pytest


@pytest.fixture
def sample_csv_data():
    """Фикстура с примером данных CSV"""
    return [
      {
          'name': 'David Chen',
          'position': 'Mobile Developer',
          'completed_tasks': '36',
          'performance': '4.6',
          'skills': 'Swift, Kotlin, React Native, iOS',
          'team': 'Mobile Team',
          'experience_years': '3'
      },
      {
          'name': 'Elena Popova',
          'position': 'Backend Developer',
          'completed_tasks': '43',
          'performance': '4.8',
          'skills': 'Java, Spring Boot, MySQL, Redis',
          'team': 'API Team',
          'experience_years': '4'
      },
      {
          'name': 'Chris Wilson',
          'position': 'DevOps Engineer',
          'completed_tasks': '39',
          'performance': '4.7',
          'skills': 'Docker, Jenkins, GitLab CI, AWS',
          'team': 'Infrastructure Team',
          'experience_years': '5'
      },
      {
          'name': 'Olga Kuznetsova',
          'position': 'Frontend Developer',
          'completed_tasks': '42',
          'performance': '4.6',
          'skills': 'Vue.js, JavaScript, Webpack, Sass',
          'team': 'Web Team',
          'experience_years': '3'
      },
      {
          'name': 'Robert Kim',
          'position': 'Data Engineer',
          'completed_tasks': '34',
          'performance': '4.7',
          'skills': 'Python, Apache Spark, Airflow, Kafka',
          'team': 'Data Team',
          'experience_years': '4'
      },
      {
          'name': 'Julia Martin',
          'position': 'QA Engineer',
          'completed_tasks': '38',
          'performance': '4.5',
          'skills': 'Playwright, Jest, API Testing',
          'team': 'Testing Team',
          'experience_years': '3'
      }
    ]


@pytest.fixture
def performance_test_data():
    """Фикстура с тестовыми данными для performance отчета"""
    return [
        {'position': 'Mobile Developer', 'performance': '4.6'},
        {'position': 'Backend Developer', 'performance': '4.8'},
        {'position': 'Mobile Developer', 'performance': '4.4'},
        {'position': 'Frontend Developer', 'performance': '4.7'},
        {'position': 'Backend Developer', 'performance': '4.9'},
        ]


@pytest.fixture
def sorting_test_data():
    return [
            {'position': 'Junior', 'performance': '3.0'},
            {'position': 'Senior', 'performance': '5.0'},
            {'position': 'Middle', 'performance': '4.0'},
            ]
