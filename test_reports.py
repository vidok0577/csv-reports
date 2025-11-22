import conftest
from reports import performance


class TestReportsModule:
    def test_performance_function_basic(self, sample_csv_data):
        """Тест базовой функциональности performance"""
        result = performance(sample_csv_data)
        
        assert 'Mobile Developer' in result
        assert 'Backend Developer' in result
        assert '4.8' in result
        assert '4.6' in result

    def test_performance_calculation(self, performance_test_data):
        """Тест правильности расчетов performance"""
        result = performance(performance_test_data)
        
        assert '4.85' in result

    def test_performance_empty_data(self):
        """Тест с пустыми данными"""
        result = performance([])
        
        # Проверяем, что функция не падает и возвращает корректную таблицу
        assert result is not None
        assert 'position' in result
        assert 'performance' in result

    def test_performance_sorting(self, sorting_test_data):
        """Тест сортировки результатов"""
        result = performance(sorting_test_data)
        
        # Проверяем порядок: Senior (5.0), Middle (4.0), Junior (3.0)
        lines = result.split('\n')
        # Ищем позиции в правильном порядке
        result_str = '\n'.join(lines)
        senior_index = result_str.find('Senior')
        middle_index = result_str.find('Middle')
        junior_index = result_str.find('Junior')
        
        assert senior_index < middle_index < junior_index
