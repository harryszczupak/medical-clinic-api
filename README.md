# Medical Clinic API

Prosty i bezpieczny system backendowy do rezerwacji wizyt lekarskich, zbudowany przy użyciu **FastAPI**, **SQLAlchemy** oraz bazy danych **PostgreSQL**. Projekt realizuje pełną rejestrację pacjentów z bezpiecznym hashowaniem haseł za pomocą algorytmu `bcrypt`.

---

## 🚀 Główne Funkcjonalności

* **Autentykacja i Bezpieczeństwo:** Rejestracja pacjentów z automatycznym hashowaniem haseł (brak czystego tekstu w bazie danych).
* **Zarządzanie bazą danych:** Wykorzystanie potężnego ORM SQLAlchemy do automatycznego generowania struktur tabel i relacji w PostgreSQL.
* **Architektura REST API:** Podział na logiczne endpointy dla Pacjentów, Lekarzy oraz Wizyt (`Appointments`).
* **Walidacja danych:** Pełna kontrola poprawności przesyłanych danych wejściowych za pomocą Pydantic v2.

---

## 🛠️ Technologie i Biblioteki

* **Framework:** FastAPI
* **Serwer:** Uvicorn
* **Baza danych:** PostgreSQL
* **ORM:** SQLAlchemy
* **Sterownik bazy:** Psycopg2
* **Kryptografia:** Bcrypt

---

