# CI-CD-Kursapp

- En liten HTTP-tjanst som vi använder i kursen CI/CD-verktyg.
- Appen är skriven av Claude.

- `GET /` svarar med en hälsning och en version. `GET /halsa` svarar `ok` och används som liveness probe i OKD.

Hälsningen kommer fran miljö-variabeln `HALSNING` och versionen från `VERSION`. Saknas de svarar tjänsten `hej` och `0.1.0`.

