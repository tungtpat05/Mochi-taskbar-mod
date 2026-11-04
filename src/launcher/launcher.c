#include <windows.h>
#include <stdio.h>
#include <wchar.h>

typedef int (*Py_BytesMain_t)(int argc, char **argv);

int WINAPI WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow) {
    // 1. Get current executable directory
    wchar_t exePath[MAX_PATH];
    GetModuleFileNameW(NULL, exePath, MAX_PATH);
    wchar_t *lastSlash = wcsrchr(exePath, L'\\');
    if (lastSlash) {
        *lastSlash = L'\0';
    }
    SetCurrentDirectoryW(exePath);

    // 2. Build paths
    wchar_t extractedDir[MAX_PATH];
    swprintf(extractedDir, MAX_PATH, L"%ls\\Mochi.exe_extracted", exePath);

    wchar_t pysideDir[MAX_PATH];
    swprintf(pysideDir, MAX_PATH, L"%ls\\PySide6", extractedDir);

    wchar_t shibokenDir[MAX_PATH];
    swprintf(shibokenDir, MAX_PATH, L"%ls\\shiboken6", extractedDir);

    wchar_t pluginsDir[MAX_PATH];
    swprintf(pluginsDir, MAX_PATH, L"%ls\\plugins", pysideDir);

    wchar_t qmlDir[MAX_PATH];
    swprintf(qmlDir, MAX_PATH, L"%ls\\qml", pysideDir);

    wchar_t dllPath[MAX_PATH];
    swprintf(dllPath, MAX_PATH, L"%ls\\python314.dll", extractedDir);

    // 3. Set DLL search directories
    SetDefaultDllDirectories(LOAD_LIBRARY_SEARCH_DEFAULT_DIRS | LOAD_LIBRARY_SEARCH_USER_DIRS);
    AddDllDirectory(extractedDir);
    AddDllDirectory(pysideDir);
    AddDllDirectory(shibokenDir);
    SetDllDirectoryW(extractedDir);

    // Prepend to PATH so child modules and native DLLs resolve
    wchar_t existingPath[32768];
    GetEnvironmentVariableW(L"PATH", existingPath, 32768);
    wchar_t newPath[32768];
    swprintf(newPath, 32768, L"%ls;%ls;%ls;%ls", extractedDir, pysideDir, shibokenDir, existingPath);
    SetEnvironmentVariableW(L"PATH", newPath);

    // 4. Set Qt and Python environment variables
    SetEnvironmentVariableW(L"QT_PLUGIN_PATH", pluginsDir);
    SetEnvironmentVariableW(L"QML2_IMPORT_PATH", qmlDir);

    wchar_t pythonPath[4096];
    swprintf(pythonPath, 4096, L"%ls;%ls\\extracted_src;%ls\\base_library.zip", extractedDir, exePath, extractedDir);
    SetEnvironmentVariableW(L"PYTHONPATH", pythonPath);
    SetEnvironmentVariableW(L"PYTHONIOENCODING", L"utf-8");

    // 5. Load python314.dll
    HMODULE hMod = LoadLibraryW(dllPath);
    if (!hMod) {
        wchar_t msg[512];
        swprintf(msg, 512, L"Failed to load python314.dll from:\n%ls\nError: %lu", dllPath, GetLastError());
        MessageBoxW(NULL, msg, L"Mochi Launcher Error", MB_ICONERROR);
        return 1;
    }

    Py_BytesMain_t pBytesMain = (Py_BytesMain_t)GetProcAddress(hMod, "Py_BytesMain");
    if (!pBytesMain) {
        MessageBoxW(NULL, L"Failed to locate Py_BytesMain entry point.", L"Mochi Launcher Error", MB_ICONERROR);
        return 1;
    }

    // 6. Run run.pyw
    char scriptPath[MAX_PATH];
    sprintf(scriptPath, "%ls\\Mochi.exe_extracted\\run.pyw", exePath);

    char *argv[] = {
        "Mochi.exe",
        scriptPath,
        NULL
    };

    return pBytesMain(2, argv);
}
