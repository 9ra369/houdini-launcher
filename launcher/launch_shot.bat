@echo off
setlocal

rem ===== Settings (can be overridden by environment variables) =====
if not defined HOUDINI_VERSION set "HOUDINI_VERSION=22.0.368"
if not defined PROJ_ROOT set "PROJ_ROOT=%~dp0..\projects"
rem ==================================================================

if "%~3"=="" (
    echo Usage: launch_shot.bat PROJ SEQ SHOT
    echo   e.g. launch_shot.bat LCH seq010 sh010
    if not defined LAUNCHER_NO_PAUSE pause
    exit /b 1
)

set "PROJ=%~1"
set "SEQ=%~2"
set "SHOT=%~3"

rem Normalize PROJ_ROOT to backslashes for cmd commands (mkdir / cd)
set "PROJ_ROOT=%PROJ_ROOT:/=\%"
for %%I in ("%PROJ_ROOT%") do set "PROJ_ROOT=%%~fI"

rem HSITE = <repo>\hsite  (Houdini reads $HSITE/houdini22.0)
for %%I in ("%~dp0..\hsite") do set "HSITE=%%~fI"
set "HSITE=%HSITE:\=/%"

set "JOB=%PROJ_ROOT%\%PROJ%"
set "SCENE_DIR=%JOB%\work\%SEQ%\%SHOT%\scenefiles\houdini"
set "JOB=%JOB:\=/%"
set "HOUDINI_HIP_DEFAULT_NAME=%PROJ%_%SEQ%_%SHOT%_v001.hip"

rem Show the selected shot on the splash screen
set "HOUDINI_SPLASH_MESSAGE=PROJ=%PROJ%   SEQ=%SEQ%   SHOT=%SHOT%"

set "HOUDINI_EXE=C:\Program Files\Side Effects Software\Houdini %HOUDINI_VERSION%\bin\houdini.exe"
if not exist "%HOUDINI_EXE%" (
    echo Houdini not found: %HOUDINI_EXE%
    if not defined LAUNCHER_NO_PAUSE pause
    exit /b 1
)

rem Create the shot folder if it does not exist, then start Houdini there.
rem Houdini uses the current folder as $HIP until the scene is saved.
if not exist "%SCENE_DIR%" mkdir "%SCENE_DIR%"
cd /d "%SCENE_DIR%"

echo PROJ=%PROJ%  SEQ=%SEQ%  SHOT=%SHOT%
echo JOB=%JOB%
echo HSITE=%HSITE%
echo HIP=%SCENE_DIR%

start "" "%HOUDINI_EXE%"
endlocal
