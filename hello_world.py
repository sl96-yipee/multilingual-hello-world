greetings = {
    "english": "Hello, World!",
    "spanish": "¡Hola, Mundo!",
    "french": "Bonjour, le Monde!",
    "german": "Hallo, Welt!",
    "italian": "Ciao, Mondo!",
    "portuguese": "Olá, Mundo!",
    "dutch": "Hallo, Wereld!",
    "russian": "Привет, мир!",
    "korean": "안녕하세요, 세계!",
    "japanese": "こんにちは、世界！",
    "chinese": "你好，世界！",
    "arabic": "مرحبا بالعالم!",
    "hindi": "नमस्ते दुनिया!",
    "thai": "สวัสดีชาวโลก!",
    "swahili": "Hujambo, Dunia!",
}

language = input("Enter a language: ").strip().lower()

if language in greetings:
    print(greetings[language])
else:
    supported = ", ".join(lang.title() for lang in sorted(greetings))
    print(f"Sorry, '{language}' is not supported yet.")
    print(f"Supported languages: {supported}")
