İŞ: Kullanıcı girişi (login) metodu

```python
# app.py
import hashlib

# Basit bir kullanıcı veritabanı (gerçek uygulamada veritabanı kullanılmalı)
USERS_DB = {
    "doffa": hashlib.sha256("Doffa123!".encode()).hexdigest(), # Örnek şifre: Doffa123!
    "kullanici": hashlib.sha256("Sifre123!".encode()).hexdigest() # Örnek şifre: Sifre123!
}

def create_password_hash(password):
    """
    Verilen şifrenin SHA256 hash'ini oluşturur.
    """
    return hashlib.sha256(password.encode()).hexdigest()

def login_user(username, password):
    """
    Kullanıcı adı ve şifre ile giriş yapmayı dener.
    """
    if username not in USERS_DB:
        print(f"Hata: '{username}' kullanıcı adı bulunamadı.")
        return False

    hashed_password = create_password_hash(password)

    if USERS_DB[username] == hashed_password:
        print(f"Başarılı: '{username}' olarak giriş yaptınız!")
        return True
    else:
        print(f"Hata: '{username}' için yanlış şifre.")
        return False

def main():
    print("----- Giriş Sistemi -----")
    username_input = input("Kullanıcı Adı: ")
    password_input = input("Şifre: ")

    if login_user(username_input, password_input):
        print("\nHoş geldiniz!")
    else:
        print("\nGiriş başarısız. Lütfen tekrar deneyin.")

if __name__ == "__main__":
    main()
```

```markdown
# Login Metodu Projesi

Bu proje, basit bir Python betiği kullanarak temel bir kullanıcı giriş (login) metodunu gösterir. Gerçek dünya uygulamaları için daha gelişmiş güvenlik önlemleri ve veritabanı entegrasyonu gereklidir.

## Özellikler

- Kullanıcı adı ve şifre ile giriş yapma.
- Şifrelerin güvenli bir şekilde hash'lenmesi (SHA256).
- Basit bir kullanıcı veritabanı simülasyonu.

## Nasıl Çalıştırılır?

1.  **Gereksinimler:** Python 3 yüklü olmalıdır.
2.  **Kodu Kaydetme:** Yukarıdaki `app.py` içeriğini `app.py` adıyla bir dosyaya kaydedin.
3.  **Çalıştırma:** Terminali açın, dosyanın kaydedildiği dizine gidin ve aşağıdaki komutu çalıştırın:

    ```bash
    python app.py
    ```

## Kullanım

Programı çalıştırdığınızda sizden bir kullanıcı adı ve şifre girmeniz istenecektir.

**Örnek Kullanıcılar:**

-   **Kullanıcı Adı:** `doffa`
    **Şifre:** `Doffa123!`

-   **Kullanıcı Adı:** `kullanici`
    **Şifre:** `Sifre123!`

Doğru bilgilerle giriş yaptığınızda "Başarılı" mesajı, yanlış bilgilerle giriş yaptığınızda ise "Hata" mesajı alırsınız.

## Güvenlik Notu

Bu örnek, şifreleri tek yönlü hash'leyerek saklama prensibini gösterir. Ancak gerçek bir uygulamada:

-   Şifreler için `bcrypt` veya `argon2` gibi daha güçlü hashing algoritmaları kullanılmalıdır.
-   Saltlama (saldırma girişimlerine karşı koruma) otomatik olarak yapılmalıdır.
-   Kullanıcı verileri bir veritabanında (örn. PostgreSQL, MySQL) saklanmalı ve güvenli bir şekilde yönetilmelidir.
-   Giriş denemesi limitleri (brute-force saldırılarını önlemek için) eklenmelidir.
```