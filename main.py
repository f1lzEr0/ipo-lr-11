import bs4
import requests
import os
import json
url ="https://mgkct.minskedu.gov.by/о-колледже/педагогический-коллектив"
info = []
category_list = []
teacher_name_list = []
try:
    site = requests.get(url)
except: 
    print("Нет интернет подключения")
    os._exit(1)
soup = bs4.BeautifulSoup(site.text, 'html.parser')
teachers = soup.find_all('h3')
categories = soup.find_all('li')
for teacher in teachers:
    teacher_name = str(teacher)
    teacher_name = teacher_name[4:-5]
    teacher_name_list.append(teacher_name)
for index, category in enumerate(categories):
    try:
        if category['class'] == ['tss']:
            true_category = str(category)
            true_category = true_category[27:-5]
            category_list.append(true_category)
    except:
        continue

for index in range(len(teacher_name_list)):
    info.append({'teacher_name':teacher_name_list[index],'teacher_category':category_list[index]})

for i in range(len(info)):
    print("-".center(60,'-'))
    print(f"{i}. Преподаватель: {info[i]["teacher_name"]}")
    print(f"должность: {info[i]["teacher_category"]}")
    print("-".center(60,'-'))
    
file1 = open("data.json", "r+", encoding = "utf-8")
json.dump(info, file1, ensure_ascii=False,indent=4)

import json
import os
import time

def create_html_from_json():
    # Чтение данных из JSON файла
    with open('data.json', 'r', encoding='utf-8') as file:
        teachers = json.load(file)
    
    # Получение времени последнего изменения файла (для статистики)
    try:
        last_modified = os.path.getmtime('data.json')
        last_modified_date = time.strftime('%d.%m.%Y', time.localtime(last_modified))
    except:
        last_modified_date = "неизвестно"
    
    # Создание HTML контента
    html_content = f'''
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Преподаватели - Категории</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }}
        
        body {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 30px;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 40px;
            color: white;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}
        
        .header h1 {{
            font-size: 2.8rem;
            margin-bottom: 10px;
            background: linear-gradient(to right, #ffffff, #e3f2fd);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        
        .header p {{
            font-size: 1.2rem;
            opacity: 0.9;
        }}
        
        .table-container {{
            background: rgba(255, 255, 255, 0.95);
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.2);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.2);
            overflow: hidden;
        }}
        
        table {{
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            margin: 0 auto;
        }}
        
        th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            font-weight: 600;
            padding: 18px 15px;
            text-align: left;
            font-size: 1.1rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            position: relative;
            overflow: hidden;
        }}
        
        th:first-child {{
            border-radius: 10px 0 0 10px;
        }}
        
        th:last-child {{
            border-radius: 0 10px 10px 0;
        }}
        
        th::after {{
            content: '';
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 3px;
            background: rgba(255, 255, 255, 0.3);
        }}
        
        td {{
            padding: 16px 15px;
            border-bottom: 1px solid #e0e0e0;
            color: #333;
            font-size: 1rem;
            transition: all 0.3s ease;
        }}
        
        tr {{
            transition: all 0.3s ease;
        }}
        
        tr:hover {{
            background: linear-gradient(90deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
            transform: translateX(5px);
        }}
        
        tr:hover td {{
            color: #667eea;
        }}
        
        tr:last-child td {{
            border-bottom: none;
        }}
        
        .teacher-name {{
            font-weight: 600;
            color: #2c3e50;
        }}
        
        .category {{
            padding: 6px 15px;
            border-radius: 20px;
            font-weight: 500;
            font-size: 0.9rem;
            display: inline-block;
        }}
        
        .category-highest {{
            background: linear-gradient(135deg, #4CAF50, #2E7D32);
            color: white;
        }}
        
        .category-first {{
            background: linear-gradient(135deg, #2196F3, #0D47A1);
            color: white;
        }}
        
        .category-second {{
            background: linear-gradient(135deg, #FF9800, #F57C00);
            color: white;
        }}
        
        .category-none {{
            background: linear-gradient(135deg, #9E9E9E, #616161);
            color: white;
        }}
        
        .category-other {{
            background: linear-gradient(135deg, #9C27B0, #6A1B9A);
            color: white;
        }}
        
        .footer {{
            text-align: center;
            margin-top: 40px;
            padding: 20px;
            color: white;
        }}
        
        .source-link {{
            display: inline-block;
            background: rgba(255, 255, 255, 0.2);
            color: white;
            padding: 12px 30px;
            border-radius: 25px;
            text-decoration: none;
            font-weight: 600;
            transition: all 0.3s ease;
            border: 2px solid rgba(255, 255, 255, 0.3);
        }}
        
        .source-link:hover {{
            background: rgba(255, 255, 255, 0.3);
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(0,0,0,0.2);
        }}
        
        .stats {{
            display: flex;
            justify-content: center;
            gap: 30px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }}
        
        .stat-item {{
            background: rgba(255, 255, 255, 0.1);
            padding: 15px 25px;
            border-radius: 10px;
            text-align: center;
            min-width: 150px;
            backdrop-filter: blur(5px);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}
        
        .stat-value {{
            font-size: 2rem;
            font-weight: bold;
            display: block;
        }}
        
        .stat-label {{
            font-size: 0.9rem;
            opacity: 0.9;
        }}
        
        @media (max-width: 768px) {{
            .container {{
                padding: 15px;
            }}
            
            .header h1 {{
                font-size: 2rem;
            }}
            
            th, td {{
                padding: 12px 10px;
                font-size: 0.9rem;
            }}
            
            .table-container {{
                padding: 15px;
            }}
            
            .stats {{
                flex-direction: column;
                align-items: center;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎓 Преподавательский состав</h1>
            <p>Информация о квалификационных категориях преподавателей</p>
        </div>
        <div class="stats">
'''


    
    html_content +='''
        </div>
        
        <div class="table-container">
            <table>
                <thead>
                    <tr>
                        <th>№</th>
                        <th>ФИО преподавателя</th>
                        <th>Квалификационная категория</th>
                    </tr>
                </thead>
                <tbody>
    '''
    
    # Добавление данных в таблицу
    for i, teacher in enumerate(teachers, 1):
        teacher_name = teacher['teacher_name'].strip()
        category = teacher['teacher_category'].strip()
        
        # Определение класса категории для стилизации
        category_lower = category.lower()
        if 'высшей' in category_lower:
            category_class = 'category-highest'
        elif 'первой' in category_lower:
            category_class = 'category-first'
        elif 'второй' in category_lower:
            category_class = 'category-second'
        elif 'без категории' in category_lower:
            category_class = 'category-none'
        else:
            category_class = 'category-other'
        
        html_content += f'''
                    <tr>
                        <td>{i}</td>
                        <td class="teacher-name">{teacher_name}</td>
                        <td><span class="category {category_class}">{category}</span></td>
                    </tr>
        '''
    
    # Закрытие HTML
    html_content += f'''
                </tbody>
            </table>
        </div>
        
        <div class="footer">
            <a href="data.json" class="source-link" download>
                📥 Скачать исходные данные (JSON)
            </a>
            <p style="margin-top: 20px; opacity: 0.8;">
                <a href = https://mgkct.minskedu.gov.by/о-колледже/педагогический-коллектив>Оригинальный источник</a>
            </p>
        </div>
    </div>
    
    <script>
        // Добавляем анимацию при загрузке
        document.addEventListener('DOMContentLoaded', function() {{
            const rows = document.querySelectorAll('tbody tr');
            rows.forEach((row, index) => {{
                row.style.opacity = '0';
                row.style.transform = 'translateX(-20px)';
                setTimeout(() => {{
                    row.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
                    row.style.opacity = '1';
                    row.style.transform = 'translateX(0)';
                }}, index * 50);
            }});
        }});
        
        // Подсветка строк при наведении
        const rows = document.querySelectorAll('tbody tr');
        rows.forEach(row => {{
            row.addEventListener('mouseenter', function() {{
                this.style.transform = 'translateX(10px)';
            }});
            row.addEventListener('mouseleave', function() {{
                this.style.transform = 'translateX(0)';
            }});
        }});
    </script>
</body>
</html>
    '''
    
    # Сохранение HTML файла
    with open('index.html', 'w', encoding='utf-8') as file:
        file.write(html_content)
    
    print(f"✅ HTML страница успешно создана!")
    print(f"📊 Обработано записей: {len(teachers)}")
    print(f"📂 Файл сохранен как: index.html")
    print(f"🌐 Откройте index.html в браузере для просмотра")

# Дополнительная функция для проверки существования файла
def check_file_exists():
    """Проверяет существование JSON файла"""
    if not os.path.exists('data.json'):
        print("❌ Ошибка: Файл data.json не найден!")
        print("   Убедитесь, что файл находится в той же директории, что и скрипт.")
        return False
    
    try:
        with open('data.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
        if not isinstance(data, list):
            print("❌ Ошибка: JSON файл должен содержать список!")
            return False
        return True
    except json.JSONDecodeError:
        print("❌ Ошибка: Файл data.json содержит некорректный JSON!")
        return False
    except Exception as e:
        print(f"❌ Ошибка при чтении файла: {e}")
        return False


    
        
# Создаем HTML страницу
result = create_html_from_json()
        
