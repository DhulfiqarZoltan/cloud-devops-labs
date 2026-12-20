# Exercise solution / Megoldás

Author / Szerző: Dr. Alwahab Dhulfiqar Zoltan

Health returns 200, but report returns 500 for a missing configured file. `curl -f` exits 22 for HTTP 500. `grep -n ERROR app.log` identifies the missing path. Correct the path to `data/report.txt`, repeat the report request and confirm 200. Historical ERROR lines remain: compare timestamps with the newest request. Grep exit 1 means no match, normally 2 means an error. Stop only the saved app PID.

A health 200, a report 500 választ ad hiányzó fájlnál. A curl -f kódja 22. A grep megmutatja a hibás útvonalat. Javítsd data/report.txt értékre, és kérd le újra a jelentést! A régi ERROR megmarad; az új kérés időbélyegét és 200-as állapotát ellenőrizd. Csak a saját mentett PID-et állítsd le.
