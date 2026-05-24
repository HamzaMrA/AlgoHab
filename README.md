# Algoritma Site

Algoritma Site, yazilim ve matematik odakli 30 algoritmayi baslangic olarak sunan bir web projesidir. FastAPI + PostgreSQL backend ve React frontend olarak tasarlanmistir.

## Ozellikler

- 3 rol: admin, moderator, user
- Kimlik dogrulama (JWT)
- Algoritma listeleme, arama ve siralama
- Algoritma detay, goruntuleme sayisi ve C++ kodu
- Kod kopyalama ile AP (Algortym Point) kazanma
- Goruntuleme ve kopyalama icin 24 saatlik AP siniri
- AP esik uzerinde yorum yapabilme
- Admin paneli: kullanici yonetimi, moderator atama, algoritma ekleme/silme
- Moderator: admin haric kullanicilari goruntuleme/silme

## Kurulum

### 1) PostgreSQL

Docker kullanmak istersen:

```
docker compose up -d
```

Yerel PostgreSQL kullaniyorsan `DATABASE_URL` bilgisini buna gore guncelle.

### 2) Backend

```
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

`.env` icinde `DATABASE_URL`, `SECRET_KEY`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` degerlerini guncelle.

Calistirma:

```
uvicorn app.main:app --reload --port 8000
```

### Veritabani Erisim ve Temel Terminal Sorgulari

Yerel PostgreSQL'e baglanmak icin (psql kuruluysa):

```bash
psql "postgresql://postgres:postgres@localhost:5432/algoritma"
```

Docker icindeki PostgreSQL'e baglanmak icin:

```bash
docker exec -it <container_name> psql -U postgres -d algoritma
```

Baglandiktan sonra calistirabilecegin temel terminal sorgulari:

```sql
-- Kayit ekleme
INSERT INTO algorithms (title, description) VALUES ('Ornek', 'Aciklama');

-- Kayit guncelleme
UPDATE algorithms SET description = 'Yeni aciklama' WHERE id = 1;

-- Kayit silme
DELETE FROM algorithms WHERE id = 1;

-- Kayit listeleme
SELECT id, title, description FROM algorithms ORDER BY id DESC;
```

### 3) Frontend

```
cd frontend
npm install
copy .env.example .env
npm run dev
```

Tarayici: `http://localhost:5173`

## Varsayilan Admin

`.env` icinde belirtilen `ADMIN_EMAIL` ve `ADMIN_PASSWORD` ile ilk admin olusur. Ilk calistirmada otomatik atanir.

## AP Kurallari

- Kod kopyalama: 24 saatte 1 kez AP kazanilir.
- Goruntuleme: Her algoritma icin 24 saatte 1 kez AP kazanilir.
- Yorum: `COMMENT_MIN_POINTS` esiginin uzerinde olan kullanicilar yorum yapabilir.

## Notlar

- Ucretli API kullanilmaz.
- Algoritma listesi baslangicta 30 kayittir, admin panelinden artirilabilir.
