import os


if __name__ == '__main__':
    print("welcone to robospeaker 1.1 created by somya")
    while True:
        x=input("enter what you want to speak: ")
        if x=="q":
            command = '''powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak('Bye bye friend')"'''
            os.system(command)
            break
        command=f'''powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak('{x}')"'''
        os.system(command)

