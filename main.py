class Caesardescriptor:
    def __init__(self, shift=1, storage_name=None):
        self.shift = shift
        self.storage_name = storage_name or '_caesar_encrypted'

    def caesar_encrypting(self, text, shift):
        res = []
        for ch in text:
            if 'a' <= ch <= 'z':
                res.append(chr((ord(ch) - ord('a') + shift) % 26 + ord('a')))
            elif 'A' <= ch <= 'Z':
                res.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
            else:
                res.append(ch)
        return ''.join(res)

    def __get__(self, instance, owner):
        if instance is None:
            return self
        encrypted = getattr(instance, self.storage_name, None)
        if encrypted is None:
            return None
        return self.caesar_encrypting(encrypted, -self.shift)

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError("Текст должен быть строкой")
        encrypted = self.caesar_encrypting(value, self.shift)
        setattr(instance, self.storage_name, encrypted)


class Atbashdescriptor:
    def __init__(self, storage_name=None):
        self.storage_name = storage_name or '_atbash_encrypted'

    def atbash_encrypting(self, text):
        low_alpha = 'abcdefghijklmnopqrstuvwxyz'
        up_alpha = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        encrypted_text = ''
        for i in text:
            if i in low_alpha:
                encrypted_text += low_alpha[25 - low_alpha.find(i)]  # 25, не 26 - index
            elif i in up_alpha:
                encrypted_text += up_alpha[25 - up_alpha.find(i)]
            else:
                encrypted_text += i
        return encrypted_text

    def __get__(self, instance, owner):
        if instance is None:
            return self
        encrypted = getattr(instance, self.storage_name, None)
        if encrypted is None:
            return None
        return self.atbash_encrypting(encrypted)

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError("Текст должен быть строкой")
        encrypted = self.atbash_encrypting(value)
        setattr(instance, self.storage_name, encrypted)


class CipherMessage:
    caesar = Caesardescriptor(shift=1)
    atbash = Atbashdescriptor()

    def __init__(self, plain_text=""):
        if plain_text:
            self.caesar = plain_text
            self.atbash = plain_text

    @property
    def caesar_encrypted(self):
        return getattr(self, '_caesar_encrypted', None)

    @property
    def atbash_encrypted(self):
        return getattr(self, '_atbash_encrypted', None)


msg = CipherMessage()
msg.caesar = "Hello, World!"
msg.atbash = "Hello, World!"

print("Расшифровка Цезаря:", msg.caesar)
print("Зашифровано Цезарем:", msg.caesar_encrypted,"\n")

print("Расшифровка Атбаша:", msg.atbash)
print("Зашифровано Атбашем:", msg.atbash_encrypted)
