@echo off
chcp 65001 > nul

set SCRIPT_NAME=scrcpy_tray

title Сборка %SCRIPT_NAME% в единый EXE

:MENU
echo ========================================================
echo Введите 1 чтобы скомпилировать %SCRIPT_NAME%.exe
echo Введите 0 чтобы отменить и выйти
echo ========================================================
set /p CHOICE="Ваш выбор (1/0): "

if "%CHOICE%"=="0" exit /b
if not "%CHOICE%"=="1" goto MENU

echo.
echo [1/4] Проверка наличия необходимых файлов...
if not exist "%SCRIPT_NAME%.py" (
    echo ОШИБКА: Файл %SCRIPT_NAME%.py не найден рядом с батником!
    pause
    exit /b
)

set ICON_ARG=
if exist "icon.ico" (
    echo [INFO] Найдена иконка icon.ico — будет вшита в EXE.
    set ICON_ARG=--icon "icon.ico"
) else (
    echo [INFO] Файл icon.ico не найден — сборка пройдет со стандартной иконкой.
)

echo [2/4] Очистка старых сборок...
if exist "%SCRIPT_NAME%.exe" del /f /q "%SCRIPT_NAME%.exe"
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "%SCRIPT_NAME%.spec" del /f /q "%SCRIPT_NAME%.spec"

echo [3/4] Запуск компиляции в один EXE файл...
python -m PyInstaller --noconfirm --onefile --console ^
    %ICON_ARG% ^
    --exclude-module tkinter ^
    --exclude-module unittest ^
    --exclude-module email ^
    --exclude-module http ^
    --exclude-module xml ^
    --exclude-module pydoc ^
    --exclude-module numpy ^
    --exclude-module scipy ^
    --exclude-module matplotlib ^
    --exclude-module cv2 ^
    "%SCRIPT_NAME%.py"

echo [4/4] Извлечение EXE и обновление кэша иконок...
if exist "dist\%SCRIPT_NAME%.exe" (
    move /y "dist\%SCRIPT_NAME%.exe" "%SCRIPT_NAME%.exe" > nul
    ie4uinit.exe -show
    if exist "build" rmdir /s /q "build"
    if exist "dist" rmdir /s /q "dist"
    if exist "%SCRIPT_NAME%.spec" del /f /q "%SCRIPT_NAME%.spec"
    echo.
    echo ========================================================
    echo УСПЕШНО! Готовый файл %SCRIPT_NAME%.exe создан.
    echo ========================================================
) else (
    echo.
    echo ОШИБКА: Файл %SCRIPT_NAME%.exe не был создан!
)

pause
