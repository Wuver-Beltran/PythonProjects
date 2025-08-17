import os
import shutil

path = input('Enter path: ')
Files = os.listdir(path)

for File in Files:
    Filename, extension = os.path.splitext(File)
    extension = extension[1:]

    if os.path.exists(path+'/'+extension):
        shutil.move(path+'/'+File, path+'/'+extension+'/'+File)
    
    else:
        os.makedirs(path+'/'+extension)
        shutil.move(path+'/'+File, path+'/'+extension+'/'+File)
