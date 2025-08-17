import os
import shutil
folder_end = 'C:\\Users\\zhdan\\Projects\\'
folder_start = 'C:\\Users\\zhdan\\saves\\'
if not os.path.exists(folder_start):
    print(f"Папка {folder_start} не существует.")
else:
    files = os.listdir(folder_start)
    for file in files:
        fullname = os.path.join(folder_start, file)
        if os.path.isfile(fullname):
            try:
                shutil.copy(fullname, folder_end)
                print(f"Файл {file} успешно скопирован в {folder_end}.")
            except Exception as e:
                print(f"Ошибка при копировании файла {file}: {e}")