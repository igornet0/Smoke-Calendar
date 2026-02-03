# Smoke Calendar

Календарь для отметок «курил/не курил» с напоминаниями и иконкой в трее.

## Запуск в режиме разработки

```bash
# Активировать виртуальное окружение (если есть)
source venv/bin/activate   # macOS/Linux
# или: venv\Scripts\activate  # Windows

# Установить зависимости (если ещё не установлены)
pip install -r requirements.txt

# Запустить приложение
python run.py
```

## Запуск в фоновом режиме (только трей)

Приложение стартует без окна — только иконка в системном трее (меню-бар на macOS). Окно можно открыть по клику по иконке или через пункт меню «Показать календарь».

```bash
python run.py --minimized
# или
python run.py --tray
```

После сборки в .app (macOS):

```bash
open "dist/Smoke Calendar.app" --args --minimized
```

## Сборка (PyInstaller)

```bash
source venv/bin/activate
pip install -r requirements.txt

# Собрать приложение
pyinstaller "Smoke Calendar.spec"
```

Результат:

- **macOS:** `dist/Smoke Calendar.app` — двойной клик или из терминала:  
  `open "dist/Smoke Calendar.app"`
- **Папка с exe (one-folder):** `dist/Smoke Calendar/` — внутри исполняемый файл `Smoke Calendar`

## Запуск собранного приложения

- **macOS:** открыть `dist/Smoke Calendar.app` или в терминале:  
  `open "dist/Smoke Calendar.app"`
- **С фоновым режимом:**  
  `open "dist/Smoke Calendar.app" --args --minimized`

При закрытии окна приложение не завершается — сворачивается в трей. Выход — через пункт меню трея «Выход».

## Иконка

Иконка приложения лежит в `resources/icon.png`. Она используется в трее (меню-бар), в заголовке окна и в приложении. При сборке PNG попадает в бандл автоматически.

Чтобы у собранного `.app` на macOS была своя иконка в Finder (вместо стандартной), нужен файл `resources/icon.icns`. Его можно создать вручную из `resources/icon.png` через «Создать иконку приложения» в Preview или скриптами `sips` + `iconutil` (см. документацию Apple по iconset).
